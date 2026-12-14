import threading
import socket

port_services = {21: "FTP", 22: "SSH",53: "DNS", 80: "HTTP", 443: "HTTPS"}


def scan_port(target_ip, port,service):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((target_ip, port))
        print(f"port {port} ({service}) is open")
        s.close()
    except socket.error:
        print(f"port {port} ({service}) is closed")
        s.close()
target = input("enter the ip address: ")
for port,service  in port_services.items():
    t = threading.Thread(target= scan_port, args = (target,port,service))
    t.start()



