import os
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

class LightNLUClassifier:
    def __init__(self, onnx_folder="./onnx_model", threshold=0.65):
        # 1. Загружаем очень быстрый "движок" токенизатора из сохраненного json
        tokenizer_path = os.path.join(onnx_folder, "tokenizer.json")
        self.tokenizer = Tokenizer.from_file(tokenizer_path)
        # Настраиваем padding/truncation как при обучении
        self.tokenizer.enable_padding(pad_id=0, pad_token="[PAD]")
        self.tokenizer.enable_truncation(max_length=64)
        
        # 2. Инициализируем сессию ONNX Runtime
        onnx_model_path = os.path.join(onnx_folder, "model.onnx")
        
        # Настройки оптимизации для слабых CPU
        opts = ort.SessionOptions()
        opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
        
        # Создаем сессию выполнения
        self.session = ort.InferenceSession(onnx_model_path, sess_options=opts, providers=['CPUExecutionProvider'])
        
        # Список интентов в строгом соответствии с ID классов при обучении
        self.labels = ["volume_up", "volume_down", "volume_on", "volume_off", "volume_set", "output_set", "output_next", "output_prev", "bluetooth_set", "bluetooth_next", "bluetooth_prev", "wifi_set", "wifi_next", "wifi_prev",
           "keylang_set", "keylang_next", "keylang_prev", "window_set", "window_next", "window_prev", "timezone_set", "timezone_next", "timezone_prev"]
        self.threshold = threshold

    def _softmax(self, x):
        e_x = np.exp(x - np.max(x))
        return e_x / e_x.sum(axis=-1)

    def predict(self, text):
        # Токенизируем текст (на выходе получаем чистый numpy структуры)
        encoded = self.tokenizer.encode(text)
        
        # Формируем входные данные для ONNX (добавляем батч-размерность 1)
        onnx_inputs = {
            "input_ids": np.array([encoded.ids], dtype=np.int64),
            "attention_mask": np.array([encoded.attention_mask], dtype=np.int64)
        }
        
        # Запускаем инференс на CPU
        onnx_outputs = self.session.run(["logits"], onnx_inputs)
        logits = onnx_outputs[0][0] # Извлекаем логиты для первой фразы в батче
        
        # Считаем вероятности через кастомный softmax (на numpy)
        probabilities = self._softmax(logits)
        best_class_id = np.argmax(probabilities)
        confidence = probabilities[best_class_id]
        
        if confidence < self.threshold:
            return "fallback_low_confidence", confidence
            
        return self.labels[best_class_id], confidence

# === Пример работы на клиенте ===
if __name__ == "__main__":
    # Инициализация нашего легкого NLU модуля
    nlu = LightNLUClassifier(onnx_folder="./onnx_model", threshold=0.6)
    
    test_phrases = [
        "компьютер сделай звук погромче пожалуйста",
        "выруби звук нафиг",
        "убавь звук на 15",
        "это смени устройство вывода",
        "вруби ка звук",  # Фраза не по теме (должна уйти в other или fallback)
        "сделай громкость на 20 процентов",      # Твоя комбинаторная фраза
        "ну это слушай переключи блютуз",
        "следующий блютуз подалуйста ну",
        "давай это предыдущий вай фай"
    ]
    
    print("Тестирование оптимизированного ONNX инференса:")
    for phrase in test_phrases:
        intent, score = nlu.predict(phrase)
        print(f"Текст: '{phrase}' -> Интент: {intent} ({score:.2%})")