import re
import subprocess

out = subprocess.check_output(["ipconfig", "/all"], text=True, encoding="cp874", errors="ignore")
dns_list = re.findall(r"DNS Servers[.\s]*:\s*([0-9a-fA-F:.]+)", out)

# print("DNS ที่ใช้อยู่:", list(dict.fromkeys(dns_list)))

KNOWN = {
    "8.8.8.8": "Google",
    "8.8.4.4": "Google",
    "1.1.1.1": "Cloudflare",
    "1.0.0.1": "Cloudflare",
    "9.9.9.9": "Quad9",
}

def get_dns():
    for ip in dict.fromkeys(dns_list):
        DNS = KNOWN.get(ip, "ISP / Router / อื่นๆ")
        # print(ip, "->", DNS)

        return DNS

# print(get_dns())