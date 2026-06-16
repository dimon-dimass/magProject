import os
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

def export_to_onnx(pytorch_model_path="./final_os_nlu_model", output_dir="./onnx_model"):
    os.makedirs(output_dir, exist_ok=True)
    
    print("Загрузка исходной PyTorch модели...")
    tokenizer = AutoTokenizer.from_pretrained(pytorch_model_path)
    model = AutoModelForSequenceClassification.from_pretrained(pytorch_model_path)
    model.eval()

    # Генерируем тестовый вход
    dummy_text = "проверка конвертации модели"
    dummy_inputs = tokenizer(dummy_text, return_tensors="pt", padding=True, truncation=True, max_length=64)
    
    # 🌟 ИСПРАВЛЕНИЕ 1: Явно извлекаем ВСЕ три тензора в правильном порядке аргументов для BERT
    input_ids = dummy_inputs["input_ids"]
    attention_mask = dummy_inputs["attention_mask"]
    token_type_ids = dummy_inputs["token_type_ids"] # Добавляем потерянный тензор типов токенов

    # Удаляем token_type_ids из тестового входа перед трассировкой
    if "token_type_ids" in dummy_inputs:
        del dummy_inputs["token_type_ids"]
    
    onnx_model_path = os.path.join(output_dir, "model.onnx")
    
    print("Экспорт в ONNX...")
    # 🌟 ИСПРАВЛЕНИЕ 2: Описываем динамические оси для ВСЕХ трех входных параметров
    torch.onnx.export(
        model,
        tuple(dummy_inputs.values()), # Передаем кортеж из 3-х элементов
        f=onnx_model_path,
        input_names=['input_ids', 'attention_mask'], # Даем имена всем трем (удалил 'token_type_ids')
        output_names=['logits'],
        dynamic_axes={
            'input_ids': {0: 'batch_size', 1: 'sequence_length'},
            'attention_mask': {0: 'batch_size', 1: 'sequence_length'},
            # 'token_type_ids': {0: 'batch_size', 1: 'sequence_length'}, # Описываем динамику для третьего
            'logits': {0: 'batch_size'}
        },
        do_constant_folding=True,
        opset_version=14
    )
    
    tokenizer.save_pretrained(output_dir)
    print(f"Успешно! ONNX модель и токенизатор сохранены в папку: {output_dir}")

if __name__ == "__main__":
    export_to_onnx()