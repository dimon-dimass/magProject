import platform

def get_system_controller():
    os_name = platform.system()
    if os_name == "Windows":
        from .win_actions import WindowsActions
        return WindowsActions()
    elif os_name == "Darwin":
        from .mac_actions import MacOSActions
        return MacOSActions()
    elif os_name == "Linux":
        from .linux_actions import LinuxActions
        return LinuxActions()
    else:
        raise NotImplementedError(f"Операционная система {os_name} не поддерживается.")