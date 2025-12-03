import socket

HOST, PORT = "172.30.137.63", 50011  # 서버 IP/포트
ENC = "utf-8"
TIMEOUT = 3.0

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as c:
    c.settimeout(TIMEOUT)
    c.sendto(b"time?\n", (HOST, PORT))
    data, _ = c.recvfrom(4096)
    print(data.decode(ENC).rstrip("\r\n"))