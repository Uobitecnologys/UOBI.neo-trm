import socket
import webbrowser
import hashlib
import secrets
import string
import time
import os
import sys



RESET = "\033[0m"
blue = "\033[94m"
cyan = "\033[36m"
red = "\033[91m"
yellow = "\033[93m"
magenta = "\033[95m"
green = "\033[92m"
white = "\033[97m"


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_intro():
    clear_screen()
    try:
        columns = os.get_terminal_size().columns
    except:
        columns = 40
    
    title = "UOBI TECHNOLOGY"
    subtitle = "PRESENTS"
    
    print("\n" * 3)
    padding = " " * max(0, (columns - len(title)) // 2)
    sys.stdout.write(padding + blue)
    for char in title:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.08)
    sys.stdout.write(RESET + "\n\n")
    
    time.sleep(1)
    sub_padding = " " * max(0, (columns - len(subtitle)) // 2)
    print(sub_padding + yellow + subtitle + RESET)
    time.sleep(1)


play_intro()
clear_screen()
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

# --- Terminal ANSI Colors ---
GREEN = "\033[92m"
CYAN = "\033[96m"
RED = "\033[91m"
YELLOW = "\033[93m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    clear_screen()
    print(f"{GREEN}{BOLD}")
    print("========================================")
    print("           NEO-MATRIX OS v1.0           ")
    print("        [ TEXT TERMINAL EDITION ]       ")
    print("========================================")
    print(f"{GRAY}       Made by UOBI Technology{RESET}\n")

def ip_resolver():
    print(f"\n{CYAN}--- [ IP RESOLVER ] ---{RESET}")
    domain = input(f"{GREEN}Target Domain URL (e.g. google.com): {RESET}").strip()
    domain = domain.replace("https://", "").replace("http://", "").replace("www.", "").split('/')[0]
    
    if not domain:
        print(f"{RED}>> Error: Domain cannot be empty.{RESET}")
        return

    print(f"{YELLOW}>> Resolving DNS...{RESET}")
    try:
        ip_addr = socket.gethostbyname(domain)
        print(f"{GREEN}>> RESOLVE SUCCESS{RESET}")
        print(f"{GREEN}>> Target    : {domain}{RESET}")
        print(f"{GREEN}>> Vector IP : {ip_addr}{RESET}")
    except Exception as e:
        print(f"{RED}>> RESOLVE FAILED: {str(e)}{RESET}")

def port_scanner():
    print(f"\n{CYAN}--- [ PORT SCANNER ] ---{RESET}")
    target = input(f"{GREEN}Target IP/Host (default: 8.8.8.8): {RESET}").strip() or "8.8.8.8"
    port_str = input(f"{GREEN}Target Port Node (default: 80): {RESET}").strip() or "80"

    if not port_str.isdigit():
        print(f"{RED}>> ERROR: Invalid port digits.{RESET}")
        return

    p_num = int(port_str)
    print(f"{YELLOW}>> Socket handshaking with {target}:{p_num}...{RESET}")

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)
        res = s.connect_ex((target, p_num))
        if res == 0:
            print(f"{GREEN}>> Node {p_num} status: CONNECTION OPEN {RESET}")
        else:
            print(f"{RED}>> Node {p_num} status: CLOSED/FILTERED {RESET}")
        s.close()
    except Exception as e:
        print(f"{RED}>> COMPILER FAULT: {str(e)}{RESET}")

def net_info():
    print(f"\n{CYAN}--- [ NETWORK INFO ] ---{RESET}")
    print(f"{YELLOW}>> Gathering network data...{RESET}")

    try:
        hostname = socket.gethostname()
        print(f"{GREEN}>> Hostname   : {hostname}{RESET}")
        local_ip = socket.gethostbyname(hostname)
        print(f"{GREEN}>> Local IP   : {local_ip}{RESET}")
    except Exception:
        print(f"{RED}>> Local IP   : Unavailable{RESET}")

    if HAS_REQUESTS:
        try:
            public_ip = requests.get("https://api.ipify.org", timeout=5).text
            print(f"{GREEN}>> Public IP  : {public_ip}{RESET}")
        except Exception:
            print(f"{RED}>> Public IP  : No internet / blocked{RESET}")
    else:
        print(f"{YELLOW}>> Public IP  : Install 'requests' (pip install requests){RESET}")

def ping_test():
    print(f"\n{CYAN}--- [ PING TEST ] ---{RESET}")
    host = input(f"{GREEN}Target Host (default: google.com): {RESET}").strip() or "google.com"

    try:
        ip = socket.gethostbyname(host)
        print(f"{YELLOW}>> Pinging {host} ({ip})...{RESET}")
    except socket.gaierror:
        print(f"{RED}>> ERROR: Could not resolve host.{RESET}")
        return

    results = []
    for i in range(1, 5):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        start = time.time()
        try:
            s.connect((ip, 443))
            elapsed = (time.time() - start) * 1000
            results.append(elapsed)
            print(f"   Attempt {i}: {GREEN}{elapsed:.1f} ms{RESET}")
        except OSError:
            try:
                s2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s2.settimeout(2)
                start2 = time.time()
                s2.connect((ip, 80))
                elapsed = (time.time() - start2) * 1000
                results.append(elapsed)
                print(f"   Attempt {i}: {GREEN}{elapsed:.1f} ms{RESET}")
                s2.close()
            except OSError:
                results.append(None)
                print(f"   Attempt {i}: {RED}Timeout{RESET}")
        finally:
            s.close()

    valid = [r for r in results if r is not None]
    if valid:
        print(f"{GREEN}>> Avg Latency: {sum(valid)/len(valid):.1f} ms{RESET}")
    else:
        print(f"{RED}>> All attempts timed out.{RESET}")

def hash_gen():
    print(f"\n{CYAN}--- [ HASH GENERATOR ] ---{RESET}")
    text = input(f"{GREEN}Enter text to hash: {RESET}")
    if not text:
        print(f"{RED}>> ERROR: Enter some text first.{RESET}")
        return

    data = text.encode("utf-8")
    md5 = hashlib.md5(data).hexdigest()
    sha1 = hashlib.sha1(data).hexdigest()
    sha256 = hashlib.sha256(data).hexdigest()

    print(f"\n{GREEN}>> MD5    : {md5}")
    print(f">> SHA1   : {sha1}")
    print(f">> SHA256 : {sha256}{RESET}")

def pass_gen():
    print(f"\n{CYAN}--- [ PASSWORD GENERATOR ] ---{RESET}")
    length_str = input(f"{GREEN}Length (8-64, default 16): {RESET}").strip() or "16"

    if not length_str.isdigit() or not (8 <= int(length_str) <= 64):
        print(f"{RED}>> ERROR: Length must be between 8 and 64.{RESET}")
        return

    length = int(length_str)
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    password = "".join(secrets.choice(alphabet) for _ in range(length))
    print(f"\n{GREEN}>> Generated Password:\n{BOLD}{password}{RESET}")

def shodan_portal():
    print(f"\n{YELLOW}>> Opening Shodan Hub in Browser...{RESET}")
    webbrowser.open("https://shodan.io")

def os_info():
    print(f"\n{CYAN}--- [ SYSTEM INFO ] ---{RESET}")
    print(f"{GREEN}Core Terminal Firmware Version: 1.0")
    print("Modules: IP | PORT | SHODAN | NET | PING | HASH | PASS")
    print("Security Patch Link: Active")
    print(f"License Status: Root Access Granted.{RESET}")
    
def credit_dev():
	print ("="*20)
	print ("Dev : UOBI technology")
	print ("="*20)
	print (" Also Try neo Gui Version too..")
	print (" (Avalible On GITHUB) ")
	

def main():
    while True:
        print_banner()
        print(f"{CYAN}[1]{RESET} IP Resolver")
        print(f"{CYAN}[2]{RESET} Port Scanner")
        print(f"{CYAN}[3]{RESET} Network Info")
        print(f"{CYAN}[4]{RESET} Ping Test")
        print(f"{CYAN}[5]{RESET} Hash Generator")
        print(f"{CYAN}[6]{RESET} Password Generator")
        print(f"{CYAN}[7]{RESET} Shodan Hub (Browser)")
        print(f"{CYAN}[8]{RESET} System Info")
        print(f"{RED}[0]   Exit System{RESET}")
        print ("[X]   Credit\n")
        
       

        choice = input(f"{GREEN}neo-os@root:~# {RESET}").strip()

        if choice == '1':
            ip_resolver()
        elif choice == '2':
            port_scanner()
        elif choice == '3':
            net_info()
        elif choice == '4':
            ping_test()
        elif choice == '5':
            hash_gen()
        elif choice == '6':
            pass_gen()
        elif choice == '7':
            shodan_portal()
        elif choice == '8':
            os_info()
        elif choice.lower() == "x":
        	credit_dev()
        elif choice == '0':
            print(f"\n{GREEN}>> Shutting down Neo-Matrix OS... Goodbye!{RESET}\n")
            sys.exit()
        else:
            print(f"{RED}>> Invalid Command!{RESET}")

        input(f"\n{GRAY}Press Enter to return to main menu...{RESET}")

if __name__ == "__main__":
    main()
        
        	
