import re
import sys
from npu_onnx import LightNLUClassifier 
from manager.actions import get_system_controller

class IntentActionMapper:
    def __init__(self, onnx_folder="./onnx_model"):
        # 1. Подключаем легкий NLU
        self.nlu = LightNLUClassifier(onnx_folder=onnx_folder, threshold=0.6)
        
        # 2. Получаем контроллер для текущей запущенной ОС (Win/Mac/Linux)
        self.os_controller = get_system_controller()
        
        # 3. Декларативный маппинг интентов на функции контроллера
        self.mappings = {
            "volume_up": self._handle_volume_up,
            "volume_down": self._handle_volume_down,
            "volume_set": self._handle_volume_set,
            "volume_off": self._handle_mute,
            "volume_on": self._handle_unmute,
            "output_change": self._handle_output_change,
            "other": self._handle_other
        }

    def _extract_number(self, text: str, default: int) -> int:
        """Вспомогательный метод регулярных выражений для поиска чисел во фразе"""
        numbers = re.findall(r'\d+', text)
        if numbers:
            return int(numbers[0])
        
        # Текстовые фолбеки (для базовых сущностей из нашего генератора)
        if any(word in text for word in ["минимум", "минимума", "минималку"]):
            return 1
        if any(word in text for word in ["максимум", "максимума", "максималку"]):
            return 100
        if any(word in text for word in ["середину", "середину", "половина", "половину", "пол силы"]):
            return 50
        if any(word in text for word in ["немного", "чуть чуть", "малёха", "совсем немного", "каплю", "чуть-чуть"]):
            return 5
        return default

    # --- Обработчики конкретных интентов ---
    def _handle_volume_up(self, text: str):
        # Ищем шаг (например, "на 10 процентов"), если нет — по умолчанию 10%
        step = self._extract_number(text, default=10)
        self.os_controller.volume_up(step=step)

    def _handle_volume_down(self, text: str):
        step = self._extract_number(text, default=10)
        self.os_controller.volume_down(step=step)

    def _handle_volume_set(self, text: str):
        val = self._extract_number(text, default=50)
        self.os_controller.volume_set(value=val)

    def _handle_mute(self, text: str):
        self.os_controller.mute()

    def _handle_unmute(self, text: str):
        self.os_controller.unmute()

    def _handle_output_change(self, text: str):
        self.os_controller.switch_to_next_output_device()

    def _handle_other(self, text: str):
        print(f"🤷 Команда '{text}' не относится к управлению ОС.")

    # --- Главная точка входа для выполнения запроса ---
    def execute(self, user_phrase: str):
        user_phrase = user_phrase.lower().strip()
        if not user_phrase:
            return

        # Шаг 1: NLU классификация через ONNX
        intent, confidence = self.nlu.predict(user_phrase)
        print(f"\n[NLU] Текст: '{user_phrase}' -> Интент: {intent} ({confidence:.2%})")

        # Шаг 2: Маршрутизация (Маппинг)
        if intent == "fallback_low_confidence":
            print("❌ Извините, команда не распознана. Повторите четче.")
            return

        handler = self.mappings.get(intent)
        if handler:
            try:
                # Шаг 3: Выполнение функции с передачей текста для экстракции сущностей
                handler(user_phrase)
            except Exception as e:
                print(f"💥 Ошибка при выполнении команды ОС: {e}", file=sys.stderr)
        else:
            print(f"⚠️ Для интента {intent} не назначен обработчик в системе.")

