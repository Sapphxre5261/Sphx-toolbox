from script.telemetry.check_telemetry import get_telemetry_policy
from script.telemetry.check_diagtrack import get_diagtrack_start_type
from rich import print 
from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt

def process_telemetry():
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
        print("[bold white][0] Back to Menu")

        selec = IntPrompt.ask("[bold green]Select")




        if selec == 0 :
            return

    

