
import socket
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

print("=" * 55)
print("           PYTHON PORT SCANNER V2")
print("=" * 55)

target = input("Enter target IP: ").strip()
target_ip = socket.gethostbyname(target)

start_time = datetime.now()
print(f"\n[+] Target       : {target}")
print(f"[+] IP Address   : {target_ip}")
print(f"[+] Scan Started : {start_time}")
print("[+] Scanning ports 1 to 5000...\n")

open_ports = []

def detect_service(port: int) -> str:
    common_services = {
        21: "FTP",
        22: "SSH",
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        135: "RPC",
        139: "NETBIOS",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        6379: "Redis",
        8080: "HTTP-ALT",
        3000: "HTTP"
    }
    return common_services.get(port, "Unknown")

def scan_port(port: int):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.3)
    result = s.connect_ex((target_ip, port))
    if result == 0:
        service = detect_service(port)
        print(f"[OPEN] Port {port:<5} | {service}")
        open_ports.append((port, service))
    s.close()

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, range(1, 5001))

print("\n" + "=" * 55)
print("                 SCAN COMPLETE")
print("=" * 55)

if open_ports:
    print("\nOpen ports found:")
    for port, service in sorted(open_ports):
        print(f"- Port {port} | {service}")

    with open("scan_results.txt", "w") as f:
        f.write(f"Target: {target}\n")
        f.write(f"IP Address: {target_ip}\n")
        f.write(f"Scan Started: {start_time}\n\n")
        f.write("Open ports found:\n")
        for port, service in sorted(open_ports):
            f.write(f"Port {port} | {service}\n")

    print("\n[+] Results saved to scan_results.txt")
else:
    print("\nNo open ports found.")
