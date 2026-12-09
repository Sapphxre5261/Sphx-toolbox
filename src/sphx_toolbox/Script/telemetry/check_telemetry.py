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


# def get_diagtrack_status() -> str:
#     try:
#         result = subprocess.run(
#             ["sc", "query", "DiagTrack"],
#             capture_output=True,
#             text=True,
#             check=False,
#         )
#         for line in result.stdout.splitlines():
#             if "STATE" in line:
#                 return line.strip()
#         return "UNKNOWN"
#     except OSError:
#         return "UNKNOWN"


# policy = get_telemetry_policy()
# diagtrack = get_diagtrack_status()

# print("AllowTelemetry policy:", policy)
# print("DiagTrack service:", diagtrack)