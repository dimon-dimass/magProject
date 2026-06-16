import json
import torch
import numpy as np
from datasets import Dataset
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    TrainingArguments, 
    Trainer,
    DataCollatorWithPadding
)
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

# 1. Настройка параметров
MODEL_NAME = "cointegrated/rubert-tiny2"
INTENTS = ["volume_up", "volume_down", "volume_on", "volume_off", "volume_set", "output_set", "output_next", "output_prev", "bluetooth_set", "bluetooth_next", "bluetooth_prev", "wifi_set", "wifi_next", "wifi_prev",
           "keylang_set", "keylang_next", "keylang_prev", "window_set", "window_next", "window_prev", "timezone_set", "timezone_next", "timezone_prev"]
NUM_LABELS = len(INTENTS)

# 2. Загрузка и подготовка данных
def prepare_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Разбиваем на train и test (80/20)
    full_ds = Dataset.from_list(data).shuffle(seed=42)
    ds = full_ds.train_test_split(test_size=0.2)
    return ds

dataset = prepare_data('dataset.json')
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def tokenize_fn(examples):
    return tokenizer(examples["text"], truncation=True, max_length=64)

tokenized_ds = dataset.map(tokenize_fn, batched=True)
data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

# 3. Метрики для валидации
def compute_metrics(pred):
    labels = pred.label_ids
    preds = pred.predictions.argmax(-1)
    precision, recall, f1, _ = precision_recall_fscore_support(labels, preds, average='weighted')
    acc = accuracy_score(labels, preds)
    return {"accuracy": acc, "f1": f1, "precision": precision, "recall": recall}

# 4. Инициализация модели
model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME, 
    num_labels=NUM_LABELS,
    id2label={i: l for i, l in enumerate(INTENTS)},
    label2id={l: i for i, l in enumerate(INTENTS)}
)

# 5. Аргументы обучения
training_args = TrainingArguments(
    output_dir="./nlu_model_checkpoints",
    learning_rate=5e-5,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    num_train_epochs=10,         # Для маленького датасета лучше побольше эпох
    weight_decay=0.01,
    eval_strategy="epoch", # Валидация после каждой эпохи
    save_strategy="epoch",
    load_best_model_at_end=True,
    logging_steps=10,
    report_to="none"             # Чтобы не требовал wandb/tensorboard
)

# 6. Запуск обучения
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_ds["train"],
    eval_dataset=tokenized_ds["test"],
    # tokenizer=tokenizer,
    data_collator=data_collator,
    compute_metrics=compute_metrics,
)

print("Начинаем обучение...")
trainer.train()

# 7. Сохранение финальной модели
model.save_pretrained("./final_os_nlu_model")
tokenizer.save_pretrained("./final_os_nlu_model")
print("Модель сохранена!")