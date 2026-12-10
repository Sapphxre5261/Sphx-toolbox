from script.telemetry.check_telemetry import get_telemetry_policy
from script.telemetry.check_diagtrack import get_diagtrack_start_type
from rich import print 
from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.console import Console
console = Console()
from script.telemetry.telemetry_settings import enable_telemetry_policy,disable_telemetry_policy
from script.telemetry.diagtrack_settings import set_diagtrack_start_type,START_DISABLED,START_AUTO,START_MANUAL

def disable_or_enable_telemetry_process():
    print("[bold white]MENU")
    print("[bold white][1] Disable Telemetry")
    print("[bold white][2] Enable Telemetry")
    print("[bold white][0] Back")

    select = IntPrompt.ask("[bold green]Select")

    if select == 1:
        disable_or_enable_telemetry_process()
        print("Disable Success")
        wait = input("Restart to take effect")
        
    if select ==2 :
        enable_telemetry_policy()
        print("Enable Success")
        wait = input("Restart to take effect")

    if select == 0 :
        return


def disable_or_ennable_diagtrack_process():
    print("[bold white]MENU")
    print("[bold white][1] Disable Diagtrack")
    print("[bold white][2] Enable Diagtrack")
    print("[bold white][0] Back")

    select = IntPrompt.ask("[bold green]Select")

    if select == 1:
        set_diagtrack_start_type(START_DISABLED,stop_service=True)
        print("Disable Success")
        wait = input("Restart to take effect")
        
    if select ==2 :
        set_diagtrack_start_type(START_MANUAL,stop_service=True)
        print("Enable Success")
        wait = input("Restart to take effect")

    if select == 0 :
        return

def process_telemetry():
    while True:
        print("[bold cyan1]TELEMETRY SETTINGS")
        STATE_TELEMETRY =0
        if STATE_TELEMETRY == 0 :
            STATUS_TELEMETRY = get_telemetry_policy()
            if STATE_TELEMETRY > 0 :
                print(f"[bold cyan1]AllowTelemetry: [bold green]ON")
            else :
                print(f"[bold cyan1]AllowTelemetry: [bold red]OFF")


            STATUS_DIAGTRACK = get_diagtrack_start_type()
            # print(type(STATUS_DIAGTRACK))
            if STATUS_DIAGTRACK is None :
                print(f"[bold cyan1]Diagtrack: [bold red]Service not found!")
            else :
                if STATUS_DIAGTRACK > 0 :
                    print(f"[bold cyan1]Diagtrack: [bold green]ON")
                else:
                    print(f"[bold cyan1]Diagtrack: [bold red]OFF")


            print("[bold white]MENU")
            print("[bold white][1] Disable or Enable Telemetry")
            print("[bold white][2] Disable or Enable Diagtrack")
            print("[bold white][0] Back")

            select = IntPrompt.ask("[bold green]Select")


            if select == 1:
                console.clear()
                disable_or_enable_telemetry_process()
                console.clear()
                


            if select == 0 :
                return

    

