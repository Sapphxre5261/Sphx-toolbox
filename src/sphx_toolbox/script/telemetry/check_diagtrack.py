import subprocess
import winreg


def debug_diagtrack() -> None:
    res = subprocess.run(
        ["sc", "query", "DiagTrack"],
        capture_output=True,
        text=True,
        check=False,
    )
    print("returncode:", res.returncode)
    print("stdout:", res.stdout.strip())
    print("stderr:", res.stderr.strip())


def get_diagtrack_start_type() -> int | None:
    # Start values: 2 = Auto, 3 = Manual, 4 = Disabled
    path = r"SYSTEM\CurrentControlSet\Services\DiagTrack"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path) as key:
            start_val, _ = winreg.QueryValueEx(key, "Start")
            return int(start_val)
    except FileNotFoundError:
        return None  # ไม่พบคีย์เซอร์วิส DiagTrack
    except OSError:
        return None


debug_diagtrack()
print("DiagTrack Start type:", get_diagtrack_start_type())