import subprocess

class LinuxActions:
    def _run_cmd(self, cmd: list):
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def volume_up(self, step: int = 10):
        # Используем стандартный amixer (работает в Debian/Ubuntu по умолчанию)
        self._run_cmd(["amixer", "-D", "pulse", "sset", "Master", f"{step}%+"])
        print(f"[Linux] Громкость увеличена на {step}%")

    def volume_down(self, step: int = 10):
        self._run_cmd(["amixer", "-D", "pulse", "sset", "Master", f"{step}%-"])
        print(f"[Linux] Громкость уменьшена на {step}%")

    def volume_set(self, value: int):
        self._run_cmd(["amixer", "-D", "pulse", "sset", "Master", f"{value}%"])
        print(f"[Linux] Громкость установлена на {value}%")