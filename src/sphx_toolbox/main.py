from lib.system import is_admin
from lib.settings import CHECK_ADMIN,CHECK_SYSTEM,DEBUG,APP_VERSION
from lib.check_system import PLATFORM,VERSION,EDITION,BUILD,OS_BUILD
from rich.prompt import Confirm, IntPrompt, Prompt
import sys
from rich import print
from rich.console import Console
from script.telemetry.telemetry_process import process_telemetry
from script.network.process_network import process_network

console = Console()
STATE_APP = 0
list_menu = ["[1] Telemetry & Diagtrack",
              "[2] Remove AI APP",
              "[3] Remove Bloatware",
              "[4] Network",
              "[5] Service",
              "[6] Tweak",
              "[7] Cleaner",
              "[0] Exit"
            ]

while True : 
  if STATE_APP == 0 :


    console.clear()

    print(f"[bold italic green]Sphx Toolbox : [bold italic bright_cyan]version {APP_VERSION}")

    if CHECK_SYSTEM == True :
      # print(PLATFORM,VERSION,EDITION,BUILD,OS_BUILD)
      print(f"[bold italic blue]OS: {PLATFORM} {VERSION} {EDITION} {BUILD} {OS_BUILD}")

    if CHECK_ADMIN == True :
      result_check_admin = is_admin()
      print("[bold italic cyan1]Run as administrator :",result_check_admin)
      if result_check_admin == False :
        print("[bold yellow]If not run with administrator privileges, it will not perform all its functions.")

    print("[bold white][MENU]")


    for i in list_menu:
      print(f"[bold white]{i}")
    
    select_menu = IntPrompt.ask("[bold green]Select")
    # print(select_menu)
    if select_menu == 1 :
      console.clear()
      process_telemetry()

    if select_menu == 4:
      console.clear()
      process_network()

    

    if select_menu == 0 :
      sys.exit()
