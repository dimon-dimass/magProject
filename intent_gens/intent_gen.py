import itertools
import random
import json  # 1. Импортируем модуль для работы с JSON

# Базовые матрицы для volume_up
actions = ["прибавь", "увеличь", "сделай", "поставь", "подними", "навали", "выставь", "выстави", "добавь", "бустани", "подкинь", "накинь", "повысь", "плюсани"] # volume_up
actions2 = ["прибавь", "увеличь", "сделай", "поставь", "подними", "навали", "выставь", "выстави", "добавь", "бустани", "подкинь", "накинь", "", "", "", "", "", "", "", "", "", ""] # volume_up
# actions = ["убавь", "уменьши", "сделай", "поставь", "снизь", "сбрось", "выставь", "выстави", "понизь", "сбавь", "скинь", "снизить", "подубавь", "минусани"] # volume_down
# actions = ["включи", "подруби", "активируй", "возобнови", "вруби", "подай", "верни"] # volume_on
# actions = ["выключи", "отруби", "выруби", "убери", "офни", "оффни", "на ноль"] # volume_off
# actions = ["выставь", "выстави", "сделай", "поставь", "определи", "крутани", "настрой"] # volume_set
# actions = ["поменяй", "смени", "выбери", "подмени", "следующее", "предыдущее", "другое", "другие", "другой"] # output_change
objects = ["звук", "громкость", "музыку", "аудио", "громкости", "звука"] # volume
# objects = ["устройство вывода", "звуковое устройство", "динамики", "наушники", "вывод звука"] # output
modifiers = ["повыше", "громче", "сильнее", "выше", "погромче", "в плюс", ""] # volume_up
# modifiers = ["пониже", "тише", "слабее", "ниже", "потише", "в минус", ""] # volume_down
percents = [*[str(i) for i in range(1,101)],*([""]*50),"немного", "чуть чуть", "малёха", "совсем немного", "каплю"] # for volume_up/down
# percents = [i for i in range(1,101)] # for volume_set
# modifiers = [] # volume_on/off
fillers = ["пожалуйста", "компьютер", "короче", "быстро", "ну", "так давай", "бы", "что бы слышно было",
            "не слышно что то", "да по яростнее", "а то не очень", "чтобы было", "а то совсем не дело", "чет не то", "так", "в общем", "слушай", "так так",
             "хотелось бы", "вот так", "да", "наверное", "может", "мб", "пойдет", "здорово если", "если", "дай подумать", "таки", "чтоб", "что же", "", "", "", "", "", "", "", "", "", ""] # volume
perc_words = ["процентов", "процентов", "процентов", "процента", ""]

dataset = []

# Перебор всех комбинаций
for act, obj, mod in itertools.product(actions, objects, modifiers):
    # Случайно добавляем слово-заполнитель
    action = random.choice(actions2)
    filler = random.choice(fillers)
    filler2 = random.choice(fillers)
    perc = random.choice(percents)
    pword = random.choice(perc_words)
    
    # Собираем фразу и очищаем от лишних пробелов
    phrase = f"{filler} {act} {obj} {mod} {filler2}".strip().replace("  ", " ")
    phrase2 = f"{filler2} {action} {obj} {mod} {filler}".strip().replace("  ", " ")
    
    dataset.append({"text": phrase, "label": 1}) # 0 - volume_up

print(f"Сгенерировано {len(dataset)} качественных фраз для интента!")

# Перебор всех комбинаций
# for act, obj in itertools.product(actions, objects):
#     # Случайно добавляем слово-заполнитель
#     # action = random.choice(actions)
#     filler = random.choice(fillers)
#     filler2 = random.choice(fillers)
#     # perc = random.choice(percents)
#     # pword = random.choice(perc_words)
    
#     # Собираем фразу и очищаем от лишних пробелов
#     # phrase = f"{filler} {act} {obj} на {perc} {pword}".strip().replace("  ", " ")
#     # phrase2 = f"{filler2} {obj} {act} на {perc} {pword}".strip().replace("  ", " ")
#     phrase = f"{filler} {act} {obj}".strip().replace("  ", " ")
#     phrase2 = f"{filler2} {obj} {act}".strip().replace("  ", " ")

#     # Исключаем явные пересечения
#     if "громче" not in phrase: 
#         dataset.append({"text": phrase, "label": 5})
#         dataset.append({"text": phrase2, "label": 5})

# print(f"Сгенерировано {len(dataset)} качественных фраз для интента!")

# 2. Запись в JSON файл
file_path = "dataset_gen.json"

with open(file_path, "w", encoding="utf-8") as f:
    ensure_ascii=False # сохраняет кириллицу красивой (не превращает в \u043f...)
    # indent=4 # делает файл читаемым (добавляет переносы строк и отступы)
    json.dump(dataset, f, ensure_ascii=False, indent=4)

print(f"Данные успешно сохранены в файл: {file_path}")