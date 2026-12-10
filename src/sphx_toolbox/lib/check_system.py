import platform
import winreg


def get_windows_info() -> dict[str, str | int | None]:
  info: dict[str, str | int | None] = {
      "platform": platform.system(),
      "release": platform.release(),
      "version": platform.version(),
      "machine": platform.machine(),
      "edition_id": None,
      "product_name": None,
      "display_version": None,
      "build": None,
      "ubr": None,
  }

  if platform.system() != "Windows":
    return info

  reg_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
  try:
    with winreg.OpenKeyEx(
        winreg.HKEY_LOCAL_MACHINE, reg_path, 0, winreg.KEY_READ
    ) as key:

      def read_val(name: str):
        try:
          val, _ = winreg.QueryValueEx(key, name)
          return val
        except FileNotFoundError:
          return None

      info["edition_id"] = read_val("EditionID")
      info["product_name"] = read_val("ProductName")
      info["display_version"] = read_val("DisplayVersion")
      info["build"] = read_val("CurrentBuild")
      info["ubr"] = read_val("UBR")
  except OSError:
    pass

  return info


# if __name__ == "__main__":
#   data = get_windows_info()
#   print(data)
#   # for k, v in data.items():
#   #   print(f"{k}: {v}")

data = get_windows_info()
# print(data)

PLATFORM: str = data['platform']
VERSION: str = data['release']
EDITION: str = data['edition_id']
BUILD: str = data['display_version']
OS_BUILD: str = data['build']
# print(PLATFORM)
# print(VERSION)
# print(EDITION)
# print(BUILD)
# print(OS_BUILD)