from lib.system import is_admin
from lib.settings import CHECK_ADMIN,CHECK_SYSTEM,DEBUG
from lib.check_system import PLATFORM,VERSION,EDITION,BUILD,OS_BUILD
from Script.telemetry.disable_telemetry import test_reg
import sys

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

if CHECK_SYSTEM == True :
  try :
    pass
  except :
    pass