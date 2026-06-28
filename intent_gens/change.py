import itertools
import random
import json

# Общие элементы для всех
common_acts = ["выбери", "смени", "определи", "переключи", "поменяй"] # intersect of actions
change_mods = ["другое", "другой", "другие", "иной", "иное", "иные"] 

next_mods = ["следующее", "некст", "следующий", "следующие", "следующая"] # general next mod

prev_mods = ["предыдущее", "предыдущие", "предыдущий", "предыдущая"] # general prev mod

# change_prefix = ["дай", "давай"]
# changeG_actions = ["выбрать", "определить", "сменить", "выберу", "сменю", "определю", "переключить", "поменять", "переключу", "поменяю", "сменим", "переключим", "поменяем", "выберем"] # general change_actions
# change_actions = ["подключить", "подключиться", "подключимся", "сопряжём", "сопряжем", "сопрягу"] # output/wifi/bluetooth
# change_postfix = ["бы"]

win_non = ["приложения", "приложух", "привожух", "программы", "", "", ""] # windows noune
win_adj = ["активное", "рабочее", "рабочие", "активные", "программные", "программное", "", "", "", ""] # windows adjastments

output_obj = ["устройство вывода", "звуковое устройство", "динамики", "динамик", "наушник", "наушники", "вывод звука", "аудио устройство", "аудио устройства", "аудио", "аудио выход", "аудиовыход"] # output

bt_obj = ["блютуз", "блютус", "валютус", "валютуз", "беспроводное", "беспроводные"] # bluetooth

wifi_obj = ["вай фай", "точка доступа", "точку доступа", "точки доступа", "беспроводная сеть", "беспроводную сеть"] #wifi

win_obj = ["окно", "окошко", "окна", "окошки"] # active windows

keylang_obj = ["язык", "раскладка", "раскладку", "язык клавиатуры"] # language

# tz_obj = ["время", "временную зону", "часовой пояс", "часы"] # time/zone

fillers = ["пожалуйста", "компьютер", "короче", "быстро", "ну", "так давай", "бы", "что бы слышно было",
            "не слышно что то", "да по яростнее", "а то не очень", "чтобы было", "а то совсем не дело", "чет не то", "так", "в общем", "слушай", "так так",
             "хотелось бы", "вот так", "да", "наверное", "может", "мб", "пойдет", "здорово если", "если", "дай подумать", "таки", "чтоб", "что же", "нужно", "крайне необходимо",
             "такие дела", "если ты понимаешь о чем я", "надеюсь правильно сказал", "блин может надо было по другому", "", "", "", "", "", "", "", "", "", ""] # volume

dataset = []


# --- 1. ГЕНЕРАЦИЯ OUTPUT_SET ---

for obj in output_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, change_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})
        
    # Вариант B: common_action + obj
    for c_act in common_acts:
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 5})

# --- 2. ГЕНЕРАЦИЯ NEXT_OUTPUT ---

for obj in output_obj:
    # Вариант A: common_acts + mod + obj
    for c_act, mod in itertools.product(common_acts, next_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 6}) 
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 6}) 
        
    # Вариант B: mod + obj
    for mod in next_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 6})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 6})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 6})
    

# --- 3. ГЕНЕРАЦИЯ OUTPUT_PREV ---

for obj in output_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, prev_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 7})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 7})
        
    # Вариант B: mod + obj
    for mod in prev_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 7})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 7})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 7})

# --- 4. ГЕНЕРАЦИЯ BLUETOOTH_SET ---

for obj in bt_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, change_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})
        
    # Вариант B: common_action + obj
    for c_act in common_acts:
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 8})

# --- 5. ГЕНЕРАЦИЯ BLUETOOTH_NEXT ---

for obj in bt_obj:
    # Вариант A: common_acts + mod + obj
    for c_act, mod in itertools.product(common_acts, next_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 9}) 
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 9}) 
        
    # Вариант B: mod + obj
    for mod in next_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 9})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 9})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 9})
    

# --- 6. ГЕНЕРАЦИЯ BLUETOOTH_PREV ---

for obj in bt_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, prev_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 10})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 10})
        
    # Вариант B: mod + obj
    for mod in prev_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 10})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 10})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(["устройство", "устройства", "девайс", ""])} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 10})


# --- 7. ГЕНЕРАЦИЯ WIFI_SET ---

for obj in wifi_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, change_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})
        
    # Вариант B: common_action + obj
    for c_act in common_acts:
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 11})

# --- 8. ГЕНЕРАЦИЯ WIFI_NEXT ---

for obj in wifi_obj:
    # Вариант A: common_acts + mod + obj
    for c_act, mod in itertools.product(common_acts, next_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 12}) 
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 12}) 
        
    # Вариант B: mod + obj
    for mod in next_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 12})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 12})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 12})
    

# --- 9. ГЕНЕРАЦИЯ WIFI_PREV ---

for obj in wifi_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, prev_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 13})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 13})
        
    # Вариант B: mod + obj
    for mod in prev_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 13})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 13})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 13})



# --- 10. ГЕНЕРАЦИЯ KLANG_SET ---

for obj in keylang_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, change_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})
        
    # Вариант B: common_action + obj
    for c_act in common_acts:
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 14})

# --- 11. ГЕНЕРАЦИЯ KLANG_NEXT ---

for obj in keylang_obj:
    # Вариант A: common_acts + mod + obj
    for c_act, mod in itertools.product(common_acts, next_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 15}) 
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 15}) 
        
    # Вариант B: mod + obj
    for mod in next_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 15})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 15})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 15})
    

# --- 12. ГЕНЕРАЦИЯ KLANG_PREV ---

for obj in keylang_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, prev_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 16})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 16})
        
    # Вариант B: mod + obj
    for mod in prev_mods:
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 16})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 16})
        p = f"{random.choice(fillers)} {mod} {obj} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 16})



# --- 13. ГЕНЕРАЦИЯ WINDOWS_SET ---

for obj in win_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, change_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})
        
    # Вариант B: common_action + obj
    for c_act in common_acts:
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 17})

# --- 14. ГЕНЕРАЦИЯ WINDOWS_NEXT ---

for obj in win_obj:
    # Вариант A: common_acts + mod + obj
    for c_act, mod in itertools.product(common_acts, next_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 18}) 
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 18}) 
        
    # Вариант B: mod + obj
    for mod in next_mods:
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 18})
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 18})
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 18})
    

# --- 15. ГЕНЕРАЦИЯ WINDOWS_PREV ---

for obj in win_obj:
       # Вариант A: common_action + mod + obj
    for c_act, mod in itertools.product(common_acts, prev_mods):
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 19})
        p = f"{random.choice(fillers)} {c_act} {random.choice(["ка", "", ""])} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 19})
        
    # Вариант B: mod + obj
    for mod in prev_mods:
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 19})
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 19})
        p = f"{random.choice(fillers)} {mod} {random.choice(win_adj)} {obj} {random.choice(win_adj)} {random.choice(fillers)}"
        dataset.append({"text": " ".join(p.split()), "label": 19})


print(f"Итого сгенерировано фраз: {len(dataset)}")

# 2. Запись в JSON файл
file_path = ".\dataset_gen.json"

with open(file_path, "w", encoding="utf-8") as f:
    ensure_ascii=False # сохраняет кириллицу красивой (не превращает в \u043f...)
    # indent=4 # делает файл читаемым (добавляет переносы строк и отступы)
    json.dump(dataset, f, ensure_ascii=False, indent=4)

print(f"Данные успешно сохранены в файл: {file_path}")