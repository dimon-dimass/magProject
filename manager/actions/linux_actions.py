import subprocess
import re
from .base_actions import BaseSystemActions

class LinuxActions(BaseSystemActions):
    """
    Реализация системных команд для Linux (Ubuntu).
    Использует wpctl (WirePlumber), стандарт управления звуком в современных системах с PipeWire.
    """
    
    def _run_cmd(self, cmd: list) -> str:
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return res.stdout.strip()
        except Exception as e:
            print(f"[Linux Error] Ошибка выполнения команды {cmd}: {e}")
            return ""

    def _get_current_volume(self) -> int:
        """Возвращает громкость в диапазоне [0, 100]"""
        # Вывод обычно формата: "Volume: 0.50" или "Volume: 0.50 [MUTED]"
        output = self._run_cmd(["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"])
        if not output:
            return 50
        try:
            match = re.search(r'Volume:\s+([\d.]+)', output)
            if match:
                # Переводим float (0.50) в проценты (50)
                return int(round(float(match.group(1)) * 100))
        except Exception as e:
            print(f"[Linux Error] Не удалось распарсить громкость: {e}")
        return 50

    def volume_up(self, step: int = 10) -> None:
        current = self._get_current_volume()
        if current >= 100:
            print("[Linux] Громкость уже на максимуме (100%)")
            return
            
        real_step = min(step, 100 - current)
        if real_step > 0:
            self.unmute() # Включаем звук, если был выключен
            # wpctl принимает шаг в виде сотых долей (например, 0.15 для 15%)
            step_float = real_step / 100.0
            self._run_cmd(["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@", f"{step_float}+"])
            print(f"[Linux] Громкость увеличена на c {current}% до {current+real_step}%")

    def volume_down(self, step: int = 10) -> None:
        current = self._get_current_volume()
        if current <= 0:
            print("[Linux] Громкость уже на минимуме (0%)")
            return
        
        real_step = min(step, 0 + current)
        if real_step > 0:
            self.unmute()

            step_float = real_step / 100.0
            self._run_cmd(["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@", f"{step_float}-"])
            print(f"[Linux] Громкость уменьшена c {current}% на {current-real_step}%")

    def volume_set(self, value: int) -> None:
        value = max(0, min(100, value))
        val_float = value / 100.0
        self._run_cmd(["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@", f"{val_float}"])
        print(f"[Linux] Громкость изменена с {self._get_current_volume()}% на {value}%")

    def mute(self) -> None:
        # В wpctl toggle-mute принимает 1 для включения mute
        self._run_cmd(["wpctl", "set-mute", "@DEFAULT_AUDIO_SINK@", "1"])
        print("[Linux] Звук выключен (Mute)")

    def unmute(self) -> None:
        # 0 для выключения mute
        self._run_cmd(["wpctl", "set-mute", "@DEFAULT_AUDIO_SINK@", "0"])
        print("[Linux] Звук включен (Unmute)")

    def output_change(self) -> None:
        print("[Linux] Переключение устройств через wpctl требует парсинга ID. Пока не реализовано.")