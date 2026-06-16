from abc import ABC, abstractmethod

class BaseSystemActions(ABC):
    """
    Абстрактный базовый класс, определяющий интерфейс для управления операционной системой.
    Все платформозависимые классы (Win, Mac, Lin) обязаны наследоваться от него
    и реализовывать все его абстрактные методы.
    """

    @abstractmethod
    def _get_current_volume(self) -> int:
        """
        Внутренний метод для получения текущего уровня громкости ОС.
        Должен возвращать целое число в диапазоне от 0 до 100.
        """
        pass

    @abstractmethod
    def volume_up(self, step: int = 10) -> None:
        """
        Увеличить громкость на заданный шаг (в процентах).
        
        :param step: Шаг изменения громкости (от 0 до 100). По умолчанию 10.
        """
        pass

    @abstractmethod
    def volume_down(self, step: int = 10) -> None:
        """
        Уменьшить громкость на заданный шаг (в процентах).
        
        :param step: Шаг изменения громкости (от 0 до 100). По умолчанию 10.
        """
        pass

    @abstractmethod
    def volume_set(self, value: int) -> None:
        """
        Установить громкость на конкретное абсолютное значение.
        
        :param value: Целевой уровень громкости в процентах (от 0 до 100).
        """
        pass

    @abstractmethod
    def mute(self) -> None:
        """
        Полностью выключить звук системы (режим без звука).
        """
        pass

    @abstractmethod
    def unmute(self) -> None:
        """
        Включить звук системы (выйти из режима без звука).
        """
        pass

    @abstractmethod
    def output_change(self) -> None:
        """
        Переключить воспроизведение звука на следующее доступное устройство вывода.
        Если устройство последнее в списке, переключить на первое (циклически).
        """
        pass