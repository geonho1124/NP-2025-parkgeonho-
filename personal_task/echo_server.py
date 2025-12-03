import socket

HOST, PORT = "0.0.0.0", 50002
ENC = "utf-8"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(100)
    print(f"[+] EchoServer listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        print(f"[+] Connected: {addr}")
        with conn, conn.makefile("r", encoding=ENC, newline="\n") as r, conn.makefile("w", encoding=ENC, newline="\n") as w:
            for line in r:
                line = line.rstrip("\n")
                if not line:
                    break
                w.write(line + "\n")
                w.flush()
        print(f"[-] Disconnected: {addr}")