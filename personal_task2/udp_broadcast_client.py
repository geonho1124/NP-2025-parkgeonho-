import socket

PORT = 50022
ENC  = "utf-8"

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as c:
    c.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    c.bind(("0.0.0.0", PORT))
    print(f"[+] Listening broadcast on 0.0.0.0:{PORT}")
    while True:
        data, addr = c.recvfrom(4096)
        print(f"[{addr[0]}:{addr[1]}] {data.decode(ENC, errors='replace').rstrip()}")