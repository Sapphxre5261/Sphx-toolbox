import winreg

TELEMETRY_PATH = r"SOFTWARE\Policies\Microsoft\Windows\DataCollection"
VALUE_NAME = "AllowTelemetry"


def _write_allow_telemetry(level: int) -> None:
    access = winreg.KEY_WRITE | winreg.KEY_WOW64_64KEY
    with winreg.CreateKeyEx(
        winreg.HKEY_LOCAL_MACHINE,
        TELEMETRY_PATH,
        reserved=0,
        access=access,
    ) as key:
        winreg.SetValueEx(key, VALUE_NAME, 0, winreg.REG_DWORD, int(level))


def disable_telemetry_policy() -> None:
    """สั่งปิดการส่งข้อมูลวินิจฉัยผ่าน Policy (ตั้ง AllowTelemetry = 0)"""
    _write_allow_telemetry(0)


def enable_telemetry_policy(level: int = 1) -> None:
    """เปิด/กำหนดระดับการส่งข้อมูลวินิจฉัยผ่าน Policy (ค่าเริ่มต้น 1 = Required)"""
    if level not in (1, 2, 3):
        raise ValueError("level สำหรับการเปิดกลับต้องเป็น 1, 2 หรือ 3")
    _write_allow_telemetry(level)


# if __name__ == "__main__":
#     # ตัวอย่าง: สั่งปิด
#     disable_telemetry_policy()

#     # ตัวอย่าง: สั่งเปิดกลับ (เช่น ระดับ 1 = Required หรือ 3 = Full)
#     enable_telemetry_policy(level=1)