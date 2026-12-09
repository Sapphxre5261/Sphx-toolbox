import ctypes
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import socket
import subprocess
import winreg


def _reg_read(hive, path: str, name: str, flags: int = winreg.KEY_READ):
  try:
    with winreg.OpenKeyEx(hive, path, 0, flags | winreg.KEY_READ) as key:
      val, _ = winreg.QueryValueEx(key, name)
      return val
  except OSError:
    return None


def _run_ps_json(ps_script: str, timeout: int = 8):
  try:
    cmd = [
        "powershell.exe",
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy",
        "Bypass",
        "-Command",
        ps_script,
    ]
    res = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=timeout,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if res.returncode != 0 or not res.stdout.strip():
      return None
    return json.loads(res.stdout)
  except Exception:
    return None


def get_full_system_info() -> dict:
  # 1. ข้อมูล OS & Build
  cv_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
  build = _reg_read(
      winreg.HKEY_LOCAL_MACHINE, cv_path, "CurrentBuild", winreg.KEY_WOW64_64KEY
  )
  ubr = _reg_read(
      winreg.HKEY_LOCAL_MACHINE, cv_path, "UBR", winreg.KEY_WOW64_64KEY
  )
  full_build = (
      f"{build}.{ubr}" if build and ubr is not None else str(build or "")
  )

  # 2. ข้อมูลหน่วยความจำ & Uptime ผ่าน Win32 API
  class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", ctypes.c_ulong),
        ("dwMemoryLoad", ctypes.c_ulong),
        ("ullTotalPhys", ctypes.c_ulonglong),
        ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong),
        ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong),
        ("ullAvailVirtual", ctypes.c_ulonglong),
        ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]

  mem = MEMORYSTATUSEX()
  mem.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
  ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem))

  uptime_ms = ctypes.windll.kernel32.GetTickCount64()
  uptime_sec = int(uptime_ms // 1000)

  # 3. ดิสก์ที่เมาท์อยู่ (เช่น C:\, D:\)
  drives = []
  for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    root = f"{letter}:\\"
    if os.path.exists(root):
      try:
        st = os.statvfs(root) if hasattr(os, "statvfs") else None
        if not st and hasattr(os, "disk_usage"):
          du = os.disk_usage(root)
          drives.append({
              "drive": root,
              "total_gb": round(du.total / (1024**3), 2),
              "used_gb": round(du.used / (1024**3), 2),
              "free_gb": round(du.free / (1024**3), 2),
          })
      except OSError:
        pass

  # 4. ฮาร์ดแวร์ผ่าน CIM (CPU, Board, BIOS, GPU, Physical Disks)
  hw_data = _run_ps_json(
      r"""
        $cpu = Get-CimInstance Win32_Processor | Select-Object -First 1 Name, Manufacturer, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed, SocketDesignation
        $cs  = Get-CimInstance Win32_ComputerSystem | Select-Object -First 1 Manufacturer, Model, SystemType
        $mb  = Get-CimInstance Win32_BaseBoard | Select-Object -First 1 Manufacturer, Product, SerialNumber
        $bio = Get-CimInstance Win32_BIOS | Select-Object -First 1 SMBIOSBIOSVersion, ReleaseDate
        $gpu = @(Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion, AdapterRAM)
        $dsk = @(Get-CimInstance Win32_DiskDrive | Select-Object Model, InterfaceType, Size)
        @{
            cpu = $cpu
            computer_system = $cs
            baseboard = $mb
            bios = $bio
            gpus = $gpu
            physical_disks = $dsk
        } | ConvertTo-Json -Depth 4 -Compress
        """
  )

  # 5. เครือข่ายพื้นฐาน
  hostname = socket.gethostname()
  try:
    local_ip = socket.gethostbyname(hostname)
  except OSError:
    local_ip = None

  return {
      "timestamp_utc": datetime.now(timezone.utc).isoformat(),
      "os": {
          "system": platform.system(),
          "release": platform.release(),
          "version": platform.version(),
          "edition_id": _reg_read(
              winreg.HKEY_LOCAL_MACHINE,
              cv_path,
              "EditionID",
              winreg.KEY_WOW64_64KEY,
          ),
          "product_name": _reg_read(
              winreg.HKEY_LOCAL_MACHINE,
              cv_path,
              "ProductName",
              winreg.KEY_WOW64_64KEY,
          ),
          "display_version": _reg_read(
              winreg.HKEY_LOCAL_MACHINE,
              cv_path,
              "DisplayVersion",
              winreg.KEY_WOW64_64KEY,
          ),
          "build": build,
          "ubr": ubr,
          "full_build": full_build,
          "arch": platform.machine(),
          "is_admin": bool(ctypes.windll.shell32.IsUserAnAdmin()),
          "uptime_seconds": uptime_sec,
      },
      "memory": {
          "load_percent": mem.dwMemoryLoad,
          "ram_total_gb": round(mem.ullTotalPhys / (1024**3), 2),
          "ram_avail_gb": round(mem.ullAvailPhys / (1024**3), 2),
          "pagefile_total_gb": round(mem.ullTotalPageFile / (1024**3), 2),
          "pagefile_avail_gb": round(mem.ullAvailPageFile / (1024**3), 2),
      },
      "network": {
          "hostname": hostname,
          "local_ip": local_ip,
          "env_computername": os.environ.get("COMPUTERNAME"),
          "username": os.environ.get("USERNAME"),
      },
      "logical_drives": drives,
      "hardware": hw_data,
  }


if __name__ == "__main__":
  info = get_full_system_info()
  print(json.dumps(info, indent=2, ensure_ascii=False))