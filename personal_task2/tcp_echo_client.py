import socket

HOST, PORT = "172.30.137.63", 50020
ENC = "utf-8"

msg = input("보낼 메시지: ")
with socket.create_connection((HOST, PORT), timeout=5) as sock:
    f = sock.makefile("r", encoding=ENC, newline="\n")
    sock.sendall((msg + "\n").encode(ENC))
    print("[서버 응답]", f.readline().rstrip("\n"))