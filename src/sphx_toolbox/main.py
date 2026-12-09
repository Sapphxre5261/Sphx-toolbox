from lib.system import is_admin
from lib.settings import CHECK_ADMIN,CHECK_SYSTEM,DEBUG
from lib.check_system import PLATFORM,VERSION,EDITION,BUILD,OS_BUILD
from Script.telemetry.disable_telemetry import test_reg
import sys
from rich import print
from rich.console import Console

console = Console()
console.clear()

if CHECK_ADMIN == True :
  try :
    if is_admin():
      if DEBUG == True :
        print("[INFO] Admin Activate !")
    else:
      if DEBUG == True :
        print("[INFO] Please run as Admin !")
        wait = input('Enter to close ...')
        sys.exit()
  except Exception as e :
    if DEBUG == True :
      print("[Error] Check permission fails : ",e)


print("[bold italic green]Sphx Toolbox")
if CHECK_SYSTEM == True :
  # print(PLATFORM,VERSION,EDITION,BUILD,OS_BUILD)
  print(f"[bold italic blue]OS: {PLATFORM} {VERSION} {EDITION} {BUILD} {OS_BUILD}")
