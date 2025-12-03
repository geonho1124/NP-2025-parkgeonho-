import json
import socket
from typing import List

ENCODING = "utf-8"
RECV_TIMEOUT = 30  # seconds


class EchoClient:
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port

    def request(self, n: int, message: str) -> List[str]:
        payload = json.dumps({"n": n, "message": message}) + "\n"
        responses: List[str] = []

        with socket.create_connection((self.host, self.port), timeout=10) as sock:
            sock.settimeout(RECV_TIMEOUT)
            f = sock.makefile(mode="r", encoding=ENCODING, newline="\n")
            sock.sendall(payload.encode(ENCODING))

            # 응답은 n줄이거나, 에러 1줄
            first = f.readline()
            if not first:
                return responses
            first_stripped = first.rstrip("\n")
            if first_stripped.startswith("ERROR:"):
                responses.append(first_stripped)
                return responses

            responses.append(first_stripped)
            for _ in range(n - 1):
                line = f.readline()
                if not line:
                    break
                responses.append(line.rstrip("\n"))
        return responses


def run_once(host: str, port: int):
    client = EchoClient(host, port)
    print(f"[+] Connected target {host}:{port}")

    raw_n = input("n (1~1000): ").strip()
    if not raw_n.isdigit():
        print("n은 정수여야 합니다.")
        return
    n = int(raw_n)
    if not (1 <= n <= 1000):
        print("n은 1~1000 사이여야 합니다.")
        return

    msg = input("message: ")

    try:
        echoes = client.request(n, msg)
        print("--- 응답 ---")
        for line in echoes:
            print(line)
        print("-----------")
    except Exception as e:
        print(f"[!] request error: {e}")

    print("[*] 연결 종료되었습니다.")


if __name__ == "__main__":
    HOST = "172.30.137.63"  # 서버 IP
    PORT = 50007            # 서버 포트
    run_once(HOST, PORT)