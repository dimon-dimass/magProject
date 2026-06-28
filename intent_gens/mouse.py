import itertools
import random
import json

# Общие элементы для всех
common_acts = ["сделай", "поставь",  "выставь", "выстави"] # intersect of actions of volume_up/down/set

up_actions = ["прибавь", "увеличь", "подними", "навали", "добавь", "бустани", "подкинь", "накинь", "повысь", "плюсани"] # volume_up
up_mods = ["повыше", "громче", "сильнее", "выше", "погромче", "в плюс"] # volume_up

down_actions = ["убавь", "уменьши", "снизь", "сбрось", "понизь", "сбавь", "скинь", "снизить", "подубавь", "минусани", "приглуши", "скрути"] # volume_down
down_mods = ["пониже", "тише", "слабее", "ниже", "потише", "в минус", "в низ"] # volume_down

set_actions = ["выставь", "выстави", "сделай", "поставь", "определи", "крутани", "настрой", "подкрути"] # volume_set

objects = ["звук", "громкость", "музыку", "аудио", "громкости", "звука"] # volume

ud_percents = [*[str(i) for i in range(1,101)],*([""]*50),"немного", "чуть чуть", "малёха", "совсем немного", "каплю"] # for volume_up/down
s_percents = [*[i for i in range(1,101)], "максимум", "минимум", "середину", "максимума", "минимума", "середины", "половину"] # for volume_set
perc_words = ["процентов", "процентов", "процентов", "процента", ""]

fillers = ["пожалуйста", "компьютер", "короче", "быстро", "ну", "так давай", "бы", "что бы слышно было",
            "не слышно что то", "да по яростнее", "а то не очень", "чтобы было", "а то совсем не дело", "чет не то", "так", "в общем", "слушай", "так так",
             "хотелось бы", "вот так", "да", "наверное", "может", "мб", "пойдет", "здорово если", "если", "дай подумать", "таки", "чтоб", "что же", "", "", "", "", "", "", "", "", "", ""] # volume

dataset = []

# --- 1. ГЕНЕРАЦИЯ VOLUME_UP ---

for obj in objects:
    # Вариант A: common_action + obj + mod
    for c_act, mod in itertools.product(common_acts, up_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {mod} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0}) # volume_up
        
    # Вариант B: obj + mod
    for mod in up_mods:
        p = f"{random.choice(fillers)} {obj} {mod} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0})
    
    # Вариант C: common_action + obj + mod + step
    for c_act, mod in itertools.product(common_acts, up_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {mod} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0}) # volume_up
        
    # Вариант D: obj + mod + step
    for mod in up_mods:
        p = f"{random.choice(fillers)} {obj} {mod} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0})

    # Вариант E: up_action + obj
    for act in up_actions:
        p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0}) # volume_up
        
    # Вариант F: up_action + obj + step
    for act in up_actions:
        p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 0})

# --- 2. ГЕНЕРАЦИЯ VOLUME_DOWN ---

for obj in objects:
       # Вариант A: common_action + obj + mod
    for c_act, mod in itertools.product(common_acts, down_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {mod} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1}) # volume_down
        
    # Вариант B: obj + mod
    for mod in down_mods:
        p = f"{random.choice(fillers)} {obj} {mod} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1})
    
    # Вариант C: common_action + obj + mod + step
    for c_act, mod in itertools.product(common_acts, down_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {mod} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1}) # volume_down
        
    # Вариант D: obj + mod + step
    for mod in down_mods:
        p = f"{random.choice(fillers)} {obj} {mod} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1})

    # Вариант E: down_action + obj
    for act in down_actions:
        p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1}) # volume_down
        
    # Вариант F: down_action + obj + step
    for act in down_actions:
        p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} на {random.choice(ud_percents)} {random.choice(perc_words)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 1})

# --- 3. ГЕНЕРАЦИЯ VOLUME_SET ---
# Здесь жесткое табу на слова up_directions и down_directions!

for act, obj in itertools.product(set_actions, objects):
    # Конструкции типа: "поставь звук на 50 %" или "сделай громкость 67"
    # Случайно выбираем предлог "на" или его отсутствие, но следим, чтобы это не превратилось в шаг
    prep = random.choice(["на", "до", "в"])
    p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} {prep} {random.choice(s_percents)} {random.choice(perc_words)}"
    dataset.append({"text": " ".join(p.split()), "label": 4}) # volume_set
    prep = random.choice(["на", "до", "в"])
    p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} {prep} {random.choice(s_percents)} {random.choice(perc_words)}"
    dataset.append({"text": " ".join(p.split()), "label": 4}) # volume_set
    prep = random.choice(["на", "до", "в"])
    p = f"{random.choice(fillers)} {act} {random.choice(["ка", "", ""])} {obj} {prep} {random.choice(s_percents)} {random.choice(perc_words)}"
    dataset.append({"text": " ".join(p.split()), "label": 4}) # volume_set

print(f"Итого сгенерировано фраз: {len(dataset)}")

# 2. Запись в JSON файл
file_path = ".\dataset_gen.json"

with open(file_path, "w", encoding="utf-8") as f:
    ensure_ascii=False # сохраняет кириллицу красивой (не превращает в \u043f...)
    # indent=4 # делает файл читаемым (добавляет переносы строк и отступы)
    json.dump(dataset, f, ensure_ascii=False, indent=4)

print(f"Данные успешно сохранены в файл: {file_path}")