import socket

HOST = "172.30.137.63"
PORT = 50001
ENC  = "utf-8"

def main():
    try:
        with socket.create_connection((HOST, PORT), timeout=10) as sock:
            f = sock.makefile("r", encoding=ENC, newline="\n")
            line = f.readline()
            if line:
                print(line.rstrip("\n"))
    except Exception as e:
        print(f"[!] error: {e}")

if __name__ == "__main__":
    main()