from script.telemetry.check_telemetry import get_telemetry_policy
from script.telemetry.check_diagtrack import get_diagtrack_start_type
from rich import print 
from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt

def process_telemetry():
    STATE_TELEMETRY =0
    if STATE_TELEMETRY == 0 :
        STATUS_TELEMETRY = get_telemetry_policy()
        print(f"AllowTelemetry: {bool(STATUS_TELEMETRY)} ")

        STATUS_DIAGTRACK = get_diagtrack_start_type()
        print(f"Diagtrack: {bool(STATUS_DIAGTRACK)}")

        selec = IntPrompt.ask("[bold white]Select")

        if selec == 0 :
            return

    

