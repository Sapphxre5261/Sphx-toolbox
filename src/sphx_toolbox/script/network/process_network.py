from rich import print 
from rich.console import Console
from rich.prompt import Confirm, IntPrompt, Prompt
console = Console()
from script.network.check_dns import get_dns
from script.network.dns_settings import set_dns_all

IPV4_Cloudflare = ["1.1.1.1", "1.0.0.1"] #Speed and No log
IPV6_Cloudflare = ["2606:4700:4700::1111", "2606:4700:4700::1001"]

IPV4_Google = ["8.8.8.8", "8.8.4.4"] #Stable
IPV6_Google = ["2001:4860:4860::8888", "2001:4860:4860::8844"]

IPV4_Quad9 = ["9.9.9.9","149.112.112.112"] #Security
IPV6_Quad9 = ["2620:fe::fe","2620:fe::9"]

IPV4_AdGuard = ["94.140.14.14","94.140.15.15"] # Ads and tracker blocking
IPV6_AdGuard = ["2a10:50c0::ad1:ff","2a10:50c0::ad2:ff"]




def process_network():

    while True :
        NOW_DNS = get_dns()
        print("[bold cyan1][Network Settings]")
        print(f"[bold cyan1]DNS = {NOW_DNS}")

        print("[bold white][1] Set Cloudflare DNS (Speed & No Log)")
        print("[bold white][2] Set Google DNS (Stable)")
        print("[bold white][3] Set Quad9 DNS (Scurity)")
        print("[bold white][4] Set AdGuard DNS (Ads and tracker blocking)")

        print("[bold white][0] Back")

        select = IntPrompt.ask("[bold green]Select")

        if select == 1 :
            console.clear()
            set_dns_all(IPV4_Cloudflare + IPV6_Cloudflare)
            wait = input("Set Cloudflare DNS complete ! \n Enter to back ..")
            console.clear()

        if select == 2 :
            console.clear()
            set_dns_all(IPV4_Google + IPV6_Google)
            wait = input("Set Google DNS complete ! \n Enter to back ..")
            console.clear()

        if select == 3 :
            console.clear()
            set_dns_all(IPV4_Quad9 + IPV6_Quad9)
            wait = input("Set Quad9 DNS complete ! \n Enter to back ..")
            console.clear()

        if select == 4 :
            console.clear()
            set_dns_all(IPV4_AdGuard + IPV6_AdGuard)
            wait = input("Set AdGuard DNS complete ! \n Enter to back ..")
            console.clear()




        if select == 0 :
                return