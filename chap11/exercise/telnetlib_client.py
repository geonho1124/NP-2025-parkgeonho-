import telnetlib

HOST = "172.30.137.63"  # ← Ubuntu 서버 IP
PORT = 50001            # ← Time 서버 포트
ENC  = "utf-8"

def main():
    with telnetlib.Telnet(HOST, PORT, timeout=5) as tn:
        # 서버가 한 줄(개행 \n) 보내고 종료
        line = tn.read_until(b"\n", timeout=3)
        print(line.decode(ENC, errors="replace").rstrip("\r\n"))

if __name__ == "__main__":
    main()