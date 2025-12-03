import socket

HOST = "172.30.137.63"
PORT = 50002
ENC  = "utf-8"

def main():
    try:
        message = input("보낼 메시지 입력: ")
        with socket.create_connection((HOST, PORT), timeout=10) as sock:
            f = sock.makefile("r", encoding=ENC, newline="\n")
            sock.sendall((message + "\n").encode(ENC))
            line = f.readline()
            if line:
                print(f"[서버 응답] {line.rstrip()}")
    except Exception as e:
        print(f"[!] error: {e}")

if __name__ == "__main__":
    main()