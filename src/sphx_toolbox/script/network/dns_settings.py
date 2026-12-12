import json
import subprocess


def get_adapters() -> list[str]:
    cmd = "Get-NetAdapter | Select-Object -ExpandProperty Name | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    if not res.stdout.strip():
        return []
    data = json.loads(res.stdout)
    return data if isinstance(data, list) else [data]


def set_dns_all(dns_list: list[str] | None) -> None:
    for name in get_adapters():
        if dns_list is None:
            cmd = f"Set-DnsClientServerAddress -InterfaceAlias '{name}' -ResetServerAddresses"
        else:
            ips = ",".join(f"'{ip}'" for ip in dns_list)
            cmd = f"Set-DnsClientServerAddress -InterfaceAlias '{name}' -ServerAddresses ({ips})"
        subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)

    subprocess.run(["ipconfig", "/flushdns"], capture_output=True, text=True)


# if __name__ == "__main__":
#     set_dns_all(IPV4_CLOUDFLARE + IPV6_CLOUDFLARE)  # ตั้งทั้ง IPv4 และ IPv6