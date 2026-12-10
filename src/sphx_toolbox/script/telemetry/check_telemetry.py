import subprocess
import winreg


def get_telemetry_policy() -> int | None:
    path = r"SOFTWARE\Policies\Microsoft\Windows\DataCollection"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path) as key:
            value, _ = winreg.QueryValueEx(key, "AllowTelemetry")
            return int(value)
    except FileNotFoundError:
        return None  # ไม่ได้ตั้งค่า AllowTelemetry ไว้ใน Policy
    except OSError:
        return None

