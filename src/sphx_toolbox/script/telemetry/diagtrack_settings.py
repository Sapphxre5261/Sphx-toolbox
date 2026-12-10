import subprocess
import winreg

DIAGTRACK_PATH = r"SYSTEM\CurrentControlSet\Services\DiagTrack"
START_AUTO = 2
START_MANUAL = 3
START_DISABLED = 4


def get_diagtrack_start_type() -> int | None:
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, DIAGTRACK_PATH) as key:
            start_val, _ = winreg.QueryValueEx(key, "Start")
            return int(start_val)
    except (FileNotFoundError, OSError):
        return None


def set_diagtrack_start_type(start_type: int, stop_service: bool = True) -> bool:
    if start_type not in (START_AUTO, START_MANUAL, START_DISABLED):
        raise ValueError("start_type must be 2 (Auto), 3 (Manual), or 4 (Disabled)")

    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            DIAGTRACK_PATH,
            access=winreg.KEY_SET_VALUE,
        ) as key:
            winreg.SetValueEx(key, "Start", 0, winreg.REG_DWORD, start_type)

        if stop_service and start_type == START_DISABLED:
            subprocess.run(
                ["sc.exe", "stop", "DiagTrack"],
                capture_output=True,
                text=True,
                check=False,
            )
        return True
    except PermissionError:
        print("ต้องรันโปรแกรมด้วยสิทธิ์ Administrator เพื่อแก้ไข Registry")
        return False
    except FileNotFoundError:
        print("ไม่พบคีย์เซอร์วิส DiagTrack")
        return False
    except OSError as e:
        print(f"เกิดข้อผิดพลาดในการเข้าถึง Registry: {e}")
        return False


if __name__ == "__main__":
    print("ค่าเดิม:", get_diagtrack_start_type())
    if set_diagtrack_start_type(START_DISABLED, stop_service=True):
        print("ค่าใหม่:", get_diagtrack_start_type())