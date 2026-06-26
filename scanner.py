"""Port scanner — see README for details."""

import socket

target_ip = "127.0.0.1"
ports = [22, 80, 443, 8080]
time_limit = 1

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(time_limit)
    connect = sock.connect_ex((target_ip, port))
    if connect == 0:
         print(f"Port {port}: open")
    else:
        print(f"Port {port} closed")
    sock.close()
