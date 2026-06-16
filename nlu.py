import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

def load_nlu_model(model_path="./final_os_nlu_model"):
    print("Загрузка модели и токенизатора...")
    # Автоматически подгружаются архитектура, веса и маппинг id2label/label2id из config.json
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    
    # Переводим модель в режим оценки (evaluation mode)
    model.eval()
    return tokenizer, model

def predict_intent(text, tokenizer, model, threshold=0.6):
    # 1. Токенизация входного текста
    inputs = tokenizer(
        text, 
        return_tensors="pt", 
        padding=True, 
        truncation=True, 
        max_length=64
    )
    
    # 2. Получение предсказания модели без расчета градиентов (экономит память и CPU)
    with torch.no_grad():
        outputs = model(**inputs)
    
    # 3. Расчет вероятностей через Softmax
    logits = outputs.logits
    probabilities = torch.nn.functional.softmax(logits, dim=-1)[0]
    
    # 4. Поиск класса с максимальной вероятностью
    best_class_id = torch.argmax(probabilities).item()
    confidence = probabilities[best_class_id].item()
    
    # Получаем текстовое имя интента
    intent_name = model.config.id2label[best_class_id]
    
    # 5. Проверка порога уверенности
    if confidence < threshold:
        return "fallback_low_confidence", confidence, probabilities
        
    return intent_name, confidence, probabilities

# === Пример использования ===
if __name__ == "__main__":
    # 1. Инициализация
    # Убедись, что путь указывает на папку с сохраненной моделью
    PATH_TO_MODEL = "./final_os_nlu_model" 
    
    try:
        tokenizer, model = load_nlu_model(PATH_TO_MODEL)
    except Exception as e:
        print(f"Ошибка загрузки. Проверь, существует ли папка {PATH_TO_MODEL}. Тест остановлен.")
        exit(1)
        
    # 2. Список твоих собственных проверочных фраз
    # Сюда можно добавлять комбинации, синонимы, фразы с шумом и опечатками
    test_phrases = [
        "компьютер сделай звук погромче пожалуйста",
        "выруби звук нафиг",
        "убавь звук",
        "это смени устройство вывода",
        "вруби ка звук",  # Фраза не по теме (должна уйти в other или fallback)
        "прибавь громкость выше"      # Твоя комбинаторная фраза
    ]
    
    print("\n" + "="*50)
    print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ NLU:")
    print("="*50)
    
    for phrase in test_phrases:
        intent, score, all_probs = predict_intent(phrase, tokenizer, model, threshold=0.65)
        
        print(f"\nВходной текст: '{phrase}'")
        
        if intent == "fallback_low_confidence":
            print(f"❌ Результат: Команда не распознана (Низкая уверенность).")
            # Находим, между какими классами колебалась модель
            top_classes = torch.topk(all_probs, k=2)
            print(f"   Возможные варианты: ")
            for idx, prob in zip(top_classes.indices, top_classes.values):
                print(f"   - {model.config.id2label[idx.item()]}: {prob.item():.2%}")
        else:
            print(f"✅ Интент: {intent} (Уверенность: {score:.2%})")

#             Давай теперь перейдем к следующему этапу, модуль выполнения команд, как корректно будет выстроить этот модуль:
# использовать бд (sqllite) с соответствие интент-метод/функция?
# или встроенной структурой данных?
# Здесь стоит учитывать эффективность в слабопроизводительных системах и исполнения для различных операционных систем (Windows, Linux, Mac)  