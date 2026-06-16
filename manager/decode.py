#!/usr/bin/env python3
import sounddevice as sd
import os
import threading
import queue
import wave
import time
from pathlib import Path
from typing import Tuple
import sys
import numpy as np
import sherpa_onnx
from words2numsrus import NumberExtractor
from manager.main_assist import IntentActionMapper
import psutil

extractor = NumberExtractor()

# Глобальная потокобезопасная очередь для аудио
audio_queue = queue.Queue()

# Настройки

def get_resources():
    """Возвращает RAM в MB и CPU в % без долгой блокировки основного потока"""
    process = psutil.Process(os.getpid())
    mem_mb = process.memory_info().rss / (1024 * 1024)
    # interval=None берет разницу с момента ПОСЛЕДНЕГО вызова cpu_percent.
    # Это не блокирует поток, в отличие от interval=0.1!
    cpu_percent = process.cpu_percent(interval=None)
    return mem_mb, cpu_percent

def monitor_idle_loop():
    """Фоновая функция, которая раз в минуту выводит ресурсы в режиме покоя"""
    # Первичный холостой вызов, чтобы инициализировать счетчик CPU
    psutil.Process(os.getpid()).cpu_percent(interval=None)
    
    while True:
        time.sleep(60) # Спим ровно минуту
        # Проверяем ресурсы только если ассистент сейчас не записывает команду (в покое)
        if not is_listening_command:
            mem, cpu = get_resources()
            print(f"\n📊 [Мониторинг ПОКОЯ] RAM: {mem:.2f} MB | CPU: {cpu:.1f}%")

def callback(indata, frames, time, status):
    """Этот метод вызывается звуковой картой при поступлении данных"""
    if status:
        print(status)
    # Копируем данные в очередь (приводим к float32)
    audio_queue.put(indata.flatten().astype(np.float32))

if __name__ == "__main__":
    recognizer = sherpa_onnx.OnlineRecognizer.from_transducer(
        encoder="am-onnx/encoder.onnx",
        decoder="am-onnx/decoder.onnx",
        joiner="am-onnx/joiner.onnx",
        tokens="lang/tokens.txt",
        num_threads=4,
        sample_rate=16000,
        dither=3e-5,
        decoding_method="modified_beam_search",
        max_active_paths=10)

    print("Загрузка NLU модели команд...")
    mapper = IntentActionMapper(onnx_folder="./onnx_model")

    sample_rate = 16000
    chunk_size = int(0.1 * sample_rate) # порции по 100мс

    stream = recognizer.create_stream()

    WAKE_WORDS = ["помощник", "подмога"]

    global is_listening_command
    is_listening_command = False

    # Тайминги
    command_start_time = 0.0
    last_text_change_time = 0.0
    
    MAX_COMMAND_DURATION = 15.0  # Максимальное время записи команды
    SILENCE_TIMEOUT = 2.5         # Время тишины (в секундах) для авто-фиксации окончания фразы

    last_text = ""

    psutil.Process(os.getpid()).cpu_percent(interval=None)

    monitor_thread = threading.Thread(target=monitor_idle_loop, daemon=True)
    monitor_thread.start()

    # Запуск захвата звука
    with sd.InputStream(samplerate=sample_rate, channels=1, callback=callback):
        print(f"\n[Система] Готов к работе. Активационное слово: '{WAKE_WORDS}'")
        print("Слушаю... (Нажмите Ctrl+C для выхода)\n")
        
        while True:
            # 1. Получаем данные из очереди
            try:
                chunk = audio_queue.get(block=False)
                stream.accept_waveform(sample_rate, chunk)
            except queue.Empty:
                # Даем процессору отдохнуть несколько миллисекунд, чтобы не загружать CPU на 100%
                time.sleep(0.01)
                continue

            # 2. Декодируем накопленные данные
            while recognizer.is_ready(stream):
                recognizer.decode_stream(stream)
            
            # 3. Выводим промежуточный результат, если он изменился
            result = recognizer.get_result(stream).lower().strip()

            if result and result != last_text:
                
                last_text_change_time = time.time()
                last_text = result
                
                # Заменяем текстовые числительные на цифры ("на десять процентов" -> "на 10 процентов")
                normalized_text = extractor.replace(result)
                print(f"\r[Слух]: {normalized_text}", end="", flush=True)
                # ЛОГИКА 1: Ожидание активационного слова
                if not is_listening_command:
                    # показываем только последние 60 символов, чтобы не ломать \r
                    short_text = normalized_text[-60:] if len(normalized_text) > 60 else normalized_text
                    print(f"\r[Поток ожидания]: {normalized_text}", end="", flush=True)

                    for wake in WAKE_WORDS:
                        if wake in normalized_text:
                            print(f"\n[🔥 Активация] Сработало слово: '{wake.upper()}'!")
                            
                            is_listening_command = True
                            active_wake_word = wake  # Запоминаем триггер для очистки в конце
                            command_start_time = time.time()
                            last_text_change_time = time.time()
                            
                            # ИСПРАВЛЕНИЕ 1: СБРАСЫВАЕМ СТРИМ СРАЗУ ПОСЛЕ АКТИВАЦИИ
                            # Это полностью стирает прошлую историю из буфера sherpa-onnx.
                            # Всё, что будет записано дальше в течение 15 секунд — чистая команда.
                            stream = recognizer.create_stream()
                            last_text = ""
                            break  # Выходим из цикла проверки слов
                else:
                    # Если мы уже записываем команду, просто выводим её прогресс
                    print(f"\r[🎤 Запись команды]: {normalized_text}", end="", flush=True)

            # Сброс фонового шума в режиме ожидания
            if not is_listening_command and result != "":
                # Если пользователь говорит без остановки уже 10 секунд и не сказал активационного слова
                # сбрасываем буфер, чтобы модель не перегружалась огромным текстом
                if time.time() - last_text_change_time > 5.0: # Если замолчал на 5 секунды
                    stream = recognizer.create_stream()
                    last_text = ""
                    print("\n[Система] Буфер ожидания очищен от фонового шума.")

            if is_listening_command:
                current_time = time.time()
                elapsed_time = current_time - command_start_time
                silence_duration = current_time - last_text_change_time

                # Условия окончания команды:
                # 1. Пользователь закончил говорить (тишина дольше SILENCE_TIMEOUT)
                # 2. Превышен жесткий лимит в 15 секунд
                if (silence_duration > SILENCE_TIMEOUT and last_text != "") or (elapsed_time >= MAX_COMMAND_DURATION):
                    
                    final_phrase = extractor.replace(last_text)
                    print(f"\n[Запись завершена] Итоговая фраза: '{final_phrase}'")
                    
                    # Очищаем фразу от активационного слова "лапка"
                    # Убираем само слово и возможные пробелы/знаки вокруг него
                    command_phrase = final_phrase.replace(active_wake_word, "").strip()
                    if command_phrase:
                        print(f"[NLU] Отправка команды на анализ: '{command_phrase}'")
                        # Передаем чистую команду в наш NLU-класс
                        
                        # Замер начала полной обработки
                        start_processing_time = time.time()

                        mapper.execute(command_phrase)

                        # ЗАМЕР КОНЦА ПОЛНОЙ ОБРАБОТКИ
                        proc_duration = (time.time() - start_processing_time) * 1000 # в мс
                        mem, cpu = get_resources()
                        print(f"📊 [Мониторинг ОБРАБОТКИ] Время выполнения: {proc_duration:.1f} ms | RAM: {mem:.2f} MB | CPU: {cpu:.1f}%")
                    else:
                        print("[Система] Пустая команда после ключевого слова.")

                    # СБРОС СТРИМА для очистки буфера распознавания речи
                    # Если этого не сделать, старый текст останется в памяти sherpa
                    stream = recognizer.create_stream()
                    
                    # Возвращаем переменные в исходное состояние ожидания
                    is_listening_command = False
                    active_wake_word = ""
                    last_text = ""
                    print(f"\n[Система] Возврат в режим ожидания!")

