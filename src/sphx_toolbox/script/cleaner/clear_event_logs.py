
import subprocess
import ctypes
import json
import os

def is_admin():
    return ctypes.windll.shell32.IsUserAnAdmin()

def run_ps(command):
    return subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=subprocess.CREATE_NO_WINDOW
    )

def get_logs():
    command = """
    Get-WinEvent -ListLog * -ErrorAction SilentlyContinue |
    Select-Object LogName, RecordCount, IsEnabled |
    ConvertTo-Json -Compress
    """

    result = run_ps(command)

    if result.returncode != 0 or not result.stdout.strip():
        return []

    try:
        data = json.loads(result.stdout)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        return []

def show_logs(logs):
    print("\n========== WINDOWS EVENT LOGS ==========\n")

    for i, log in enumerate(logs, 1):
        name = log.get("LogName", "")
        count = log.get("RecordCount") or 0
        enabled = log.get("IsEnabled", False)

        status = "Enabled" if enabled else "Disabled"

        print(f"[{i:03}] {name}")
        print(f"      Events : {count:,}")
        print(f"      Status : {status}\n")

    print(f"Total Logs: {len(logs)}")

def clear_log(name):
    safe_name = name.replace("'", "''")

    command = (
        f"Clear-EventLog -LogName '{safe_name}' "
        "-ErrorAction Stop"
    )

    return run_ps(command)

def main():
    os.system("cls")

    print("=" * 45)
    print("       WINDOWS EVENT LOG MANAGER")
    print("=" * 45)

    if not is_admin():
        print("\n[ERROR] Please run as Administrator.")
        input("\nPress Enter to exit...")
        return

    print("\n[+] Administrator: Active")
    print("[+] Loading Event Logs...")

    logs = get_logs()

    if not logs:
        print("[ERROR] Cannot retrieve Event Logs.")
        return

    while True:
        print("\n========== MENU ==========")
        print("[1] List Event Logs")
        print("[2] Clear Selected Log")
        print("[3] Refresh")
        print("[0] Exit")

        choice = input("\nSelect: ").strip()

        if choice == "1":
            show_logs(logs)

        elif choice == "2":
            show_logs(logs)

            try:
                index = int(input("\nEnter Log Number: ")) - 1

                if index < 0 or index >= len(logs):
                    print("[ERROR] Invalid selection.")
                    continue

                name = logs[index]["LogName"]

                confirm = input(
                    f"\nConfirm clearing '{name}'? (yes/no): "
                ).strip().lower()

                if confirm != "yes":
                    print("[CANCELLED]")
                    continue

                result = clear_log(name)

                if result.returncode == 0:
                    print(f"\n[SUCCESS] Cleared: {name}")
                else:
                    print(f"\n[ERROR] {result.stderr.strip()}")

                logs = get_logs()

            except ValueError:
                print("[ERROR] Please enter a valid number.")

        elif choice == "3":
            print("\n[+] Refreshing...")
            logs = get_logs()
            print(f"[+] Found {len(logs)} logs.")

        elif choice == "0":
            print("\nGoodbye.")
            break

        else:
            print("[ERROR] Invalid menu.")

if __name__ == "__main__":
    main()
