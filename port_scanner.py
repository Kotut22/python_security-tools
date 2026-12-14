
import socket
port_services = {21: "FTP", 22: "SSH",53: "DNS", 80: "HTTP", 443: "HTTPS"}


def scan_port(target_ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((target_ip, port))
        print(f"port {port} ({port_services[port]}) is open")
        s.close()
    except socket.error:
        print(f"port {port} ({port_services[port]}) is closed")
        s.close()

for p in port_services:
    scan_port("8.8.8.8",p)


