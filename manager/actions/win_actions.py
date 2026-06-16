import ctypes
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from pycaw.utils import AudioUtilities as pycaw_utils
from .base_actions import BaseSystemActions

class WindowsActions(BaseSystemActions):
    """
    Реализация системных команд для операционной системы Windows.
    Использует Core Audio API через библиотеку pycaw для управления звуком.
    """
    
    def __init__(self):
        try:
            # 1. Получаем доступ к системному перечислителю устройств
            device_enumerator = AudioUtilities.GetDeviceEnumerator()
            # 2. Получаем устройство воспроизведения (eRender) по умолчанию (eMultimedia)
            # Константы: 0 = eRender (вывод), 0 = eMultimedia (мультимедиа роль)
            default_device = device_enumerator.GetDefaultAudioEndpoint(0, 0)
            
            # 3. Корректный метод активации интерфейса в новых версиях pycaw
            interface = default_device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            self.volume_ctrl = ctypes.cast(interface, ctypes.POINTER(IAudioEndpointVolume))
            print("[Windows Init] Успешное подключение к аудиосистеме по умолчанию.")
        except Exception as e:
            print(f"[Windows Init Error] Не удалось получить доступ к аудиосистеме: {e}")
            self.volume_ctrl = None

    def _get_current_volume(self) -> int:
        """
        Возвращает текущую системную громкость Windows в диапазоне [0, 100].
        """
        if not self.volume_ctrl:
            return 0
        try:
            return int(round(self.volume_ctrl.GetMasterVolumeLevelScalar() * 100))
        except Exception as e:
            print(f"[Windows Error] Ошибка чтения громкости: {e}")
            return 0

    def volume_up(self, step: int = 10) -> None:
        """
        Увеличить громкость на заданный шаг. Автоматически ограничивает значение на 100%.
        """
        if not self.volume_ctrl:
            return
            
        current = self._get_current_volume()
        # Гарантируем, что значение не превысит 100
        new_vol = min(100, current + step)
        self.volume_set(new_vol)
        print(f"[Windows Actions] Громкость увеличена: {current}% -> {new_vol}%")

    def volume_down(self, step: int = 10) -> None:
        """
        Уменьшить громкость на заданный шаг. Автоматически ограничивает значение на 0%.
        """
        if not self.volume_ctrl:
            return
            
        current = self._get_current_volume()
        # Гарантируем, что значение не упадет ниже 0
        new_vol = max(0, current - step)
        self.volume_set(new_vol)
        print(f"[Windows Actions] Громкость уменьшена: {current}% -> {new_vol}%")

    def volume_set(self, value: int) -> None:
        """
        Установить громкость на точное значение от 0 до 100.
        Внутри метода происходит безопасная валидация границ.
        """
        if not self.volume_ctrl:
            return
            
        # Защитная валидация входных данных на уровне API, чтобы не сломать COM-интерфейс
        value = max(0, min(100, value))
            
        try:
            # Переводим шкалу 0-100 в шкалу 0.0-1.0, которую ждет pycaw
            self.volume_ctrl.SetMasterVolumeLevelScalar(value / 100.0, None)
            print(f"[Windows Actions] Установлена громкость: {value}%")
        except Exception as e:
            print(f"[Windows Error] Не удалось установить громкость: {e}")

    def mute(self) -> None:
        """Полностью выключает звук"""
        if not self.volume_ctrl: return
        try:
            # 1 в Core Audio означает True (заглушить)
            self.volume_ctrl.SetMute(1, None)
            print("[Windows] Звук выключен")
        except Exception as e:
            print(f"[Windows Error] Не удалось выключить звук: {e}")

    def unmute(self) -> None:
        """Включает звук обратно"""
        if not self.volume_ctrl: return
        try:
            # 0 означает False (снять заглушку)
            self.volume_ctrl.SetMute(0, None)
            print("[Windows] Звук включен")
        except Exception as e:
            print(f"[Windows Error] Не удалось включить звук: {e}")

    # --- Новый метод: Переключение устройств вывода ---

    def output_change(self) -> None:
        """
        Находит все активные устройства воспроизведения (eRender),
        определяет текущее устройство по умолчанию и переключает на следующее по списку.
        """
        try:
            # 1. Получаем перечислитель всех аудиоустройств в системе
            device_enumerator = AudioUtilities.GetDeviceEnumerator()
            
            # Получаем только активные (state == 1) устройства вывода (eRender)
            collection = device_enumerator.EnumAudioEndpoints(0, 1)
            count = collection.GetCount()
            
            if count <= 1:
                print("[Windows] Доступно только одно устройство вывода. Переключение невозможно.")
                return

            # 2. Получаем ID текущего устройства по умолчанию
            default_device = device_enumerator.GetDefaultAudioEndpoint(0, 0)
            default_id = default_device.GetId()

            # 3. Собираем список всех ID и их понятных имен
            devices_list = []
            current_index = -1

            for i in range(count):
                dev = collection.Item(i)
                dev_id = dev.GetId()
                devices_list.append(dev)
                if dev_id == default_id:
                    current_index = i

            # 4. Вычисляем индекс следующего устройства
            next_index = (current_index + 1) % count
            next_device = devices_list[next_index]

            # 5. Установка устройства по умолчанию в Windows
            interface = next_device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            self.volume_ctrl = ctypes.cast(interface, ctypes.POINTER(IAudioEndpointVolume))
            
            print(f"[Windows] Ассистент переключился на аудиовыход с индексом [{next_index}].")
            # Читаем громкость на новом девайсе для проверки связи
            print(f"[Windows] Текущая громкость нового устройства: {self._get_current_volume()}%")

        except Exception as e:
            print(f"[Windows Error] Ошибка при переключении устройств: {e}")