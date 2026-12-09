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
            print(f"[bold yellow]AllowTelemetry: [bold green]ON")
        else :
            print(f"[bold yellow]AllowTelemetry: [bold red]OFF")


        STATUS_DIAGTRACK = get_diagtrack_start_type()
        print(f"[bold yellow]Diagtrack: ",bool(STATUS_DIAGTRACK))

        selec = IntPrompt.ask("[bold white]Select")

        if selec == 0 :
            return

    

