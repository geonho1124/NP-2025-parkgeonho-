import socket

HOST, PORT = "0.0.0.0", 50003
ENC = "utf-8"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(100)
    print(f"[+] NumberServer listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        print(f"[+] Connected: {addr}")
        with conn, conn.makefile("r", encoding=ENC, newline="\n") as r, conn.makefile("w", encoding=ENC, newline="\n") as w:
            line = r.readline()
            if not line:
                print(f"[-] Disconnected(no data): {addr}")
                continue
            line = line.strip()
            try:
                n = int(line)
                w.write(str(n + 1) + "\n")
            except ValueError:
                w.write("ERROR: integer required\n")
            w.flush()
        print(f"[-] Disconnected: {addr}")