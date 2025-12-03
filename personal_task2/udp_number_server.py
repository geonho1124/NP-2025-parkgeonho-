import socket
HOST, PORT, ENC = "0.0.0.0", 50021, "utf-8"

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"[+] UDP Number listening on {HOST}:{PORT}")
    while True:
        data, addr = s.recvfrom(2048)
        line = data.decode(ENC, errors="replace").strip()
        try:
            n = int(line)
            reply = f"{n+1}\n"
        except ValueError:
            reply = "ERROR: integer required\n"
        s.sendto(reply.encode(ENC), addr)