# number_client_input.py
import socket

HOST = "172.30.137.63"
PORT = 50003
ENC  = "utf-8"

def main():
    try:
        num = input("정수 입력: ")
        with socket.create_connection((HOST, PORT), timeout=10) as sock:
            f = sock.makefile("r", encoding=ENC, newline="\n")
            sock.sendall((num + "\n").encode(ENC))
            line = f.readline()
            if line:
                print(f"[서버 응답] {line.rstrip()}")
    except Exception as e:
        print(f"[!] error: {e}")

if __name__ == "__main__":
    main()