
import subprocess
import ctypes
import json
import os

def run_ps(command):
    return subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

def is_admin():
    return ctypes.windll.shell32.IsUserAnAdmin()

def get_logs():
    ps = """
    Get-WinEvent -ListLog * -ErrorAction SilentlyContinue |
    Select-Object LogName, RecordCount, IsEnabled,
                  LogMode, MaximumSizeInBytes |
    ConvertTo-Json -Depth 3 -Compress
    """

    result = run_ps(ps)

    try:
        data = json.loads(result.stdout)
        return data if isinstance(data, list) else [data]
    except:
        return []

def list_logs(logs):
    print("\n========== EVENT LOGS ==========\n")

    for i, log in enumerate(logs, 1):
        print(f"[{i}] {log.get('LogName')}")
        print(f"    Events : {log.get('RecordCount') or 0}")
        print(f"    Enabled: {log.get('IsEnabled')}")
        print(f"    Mode   : {log.get('LogMode')}")
        print()

    print(f"Total: {len(logs)}")

def show_detail(logs):
    list_logs(logs)

    try:
        index = int(input("Log number: ")) - 1
        log = logs[index]
    except (ValueError, IndexError):
        print("[ERROR] Invalid selection")
        return

    print("\n========== DETAILS ==========")

    for key, value in log.items():
        print(f"{key}: {value}")

def export_log(logs):
    list_logs(logs)

    try:
        index = int(input("Log number: ")) - 1
        name = logs[index]["LogName"]
    except (ValueError, IndexError):
        print("[ERROR] Invalid selection")
        return

    os.makedirs("EventLogBackup", exist_ok=True)

    safe_name = name.replace("/", "_").replace("\\", "_")
    path = os.path.abspath(
        os.path.join("EventLogBackup", safe_name + ".evtx")
    )

    command = (
        f"wevtutil.exe epl {json.dumps(name)} "
        f"{json.dumps(path)}"
    )

    result = subprocess.run(command, shell=True)

    if result.returncode == 0:
        print(f"[SUCCESS] Exported: {path}")
    else:
        print("[ERROR] Export failed")

def service_status():
    result = run_ps(
        "Get-Service EventLog | "
        "Select-Object Name, Status, StartType | "
        "ConvertTo-Json -Compress"
    )

    print("\n========== EVENT LOG SERVICE ==========")
    print(result.stdout or result.stderr)

def audit_status():
    print("\n========== AUDIT POLICY ==========")
    result = subprocess.run(
        ["auditpol.exe", "/get", "/category:*"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace"
    )
    print(result.stdout or result.stderr)

def main():
    os.system("cls")

    print("=" * 45)
    print("       WINDOWS EVENT LOG MANAGER")
    print("=" * 45)

    if not is_admin():
        print("\n[WARNING] Run as Administrator for full access.")

    while True:
        print("""
[1] List All Event Logs
[2] View Log Details
[3] Refresh Event Logs
[4] Event Log Service Status
[5] Audit Policy Status
[6] Export Event Log
[0] Exit
""")

        choice = input("Select: ").strip()

        if choice == "0":
            break

        elif choice == "4":
            service_status()

        elif choice == "5":
            audit_status()

        elif choice in ("1", "2", "3", "6"):
            logs = get_logs()

            if not logs:
                print("[ERROR] Unable to retrieve logs")
                continue

            if choice == "1":
                list_logs(logs)

            elif choice == "2":
                show_detail(logs)

            elif choice == "3":
                print(f"[SUCCESS] Loaded {len(logs)} logs")

            elif choice == "6":
                export_log(logs)

        else:
            print("[ERROR] Invalid option")

        input("\nPress Enter to continue...")
        os.system("cls")

if __name__ == "__main__":
    main()
