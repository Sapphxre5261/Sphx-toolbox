import json
import subprocess

def is_bthserv_running() -> dict:
    ps_cmd = (
        "Get-Service -Name 'bthserv' -ErrorAction SilentlyContinue | "
        "Select-Object Name, DisplayName, Status, StartType | "
        "ConvertTo-Json -Compress"
    )
    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if res.returncode != 0 or not res.stdout.strip():
            return {"running": False, "status": "NotFound", "start_type": None}

        data = json.loads(res.stdout)
        # รองรับทั้งกรณี Status เป็นตัวเลข (4 = Running) หรือข้อความ ("Running")
        status_val = data.get("Status")
        running = status_val == 4 or str(status_val).strip().lower() == "running"

        return {
            "running": running,
            "name": data.get("Name"),
            "display_name": data.get("DisplayName"),
            "status": status_val,
            "start_type": data.get("StartType"),
        }
    except Exception as e:
        return {"running": False, "error": str(e)}

print(is_bthserv_running())