import subprocess
import re

class MacOSActions:
    def _run_applescript(self, script: str) -> str:
        res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
        return res.stdout.strip()

    def _get_current_volume(self) -> int:
        try:
            res = self._run_applescript("output volume of (get volume settings)")
            return int(res)
        except:
            return 50

    def volume_up(self, step: int = 10):
        current = self._get_current_volume()
        new_vol = min(100, current + step)
        self.volume_set(new_vol)

    def volume_down(self, step: int = 10):
        current = self._get_current_volume()
        new_vol = max(0, current - step)
        self.volume_set(new_vol)

    def volume_set(self, value: int):
        # На macOS громкость задается от 0 до 7 системно, но через AppleScript можно от 0 до 100
        self._run_applescript(f"set volume output volume {value}")
        print(f"[macOS] Громкость установлена на {value}%")