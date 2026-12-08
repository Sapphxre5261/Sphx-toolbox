import ctypes
import sys

from Script.telemetry.disable_telemetry import test_reg


def is_admin() -> bool:
  if sys.platform != "win32":
    return False
  try:
    return bool(ctypes.windll.shell32.IsUserAnAdmin())
  except AttributeError:
    return False


# if __name__ == "__main__":
#   if is_admin():
#     print("กำลังรันด้วยสิทธิ์ Administrator")
#   else:
#     print("ยังไม่ได้เปิดด้วยสิทธิ์ Administrator")


# test_reg()