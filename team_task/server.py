import argparse
import json
import socket
import threading
from typing import Optional, Tuple

ENCODING = "utf-8"
MAX_N = 1000
RECV_TIMEOUT = 60  # seconds


class EchoRequest:
    def __init__(self, n: int, message: str):
        self.n = n
        self.message = message

    @staticmethod
    def from_json_line(line: str) -> "EchoRequest":
        try:
            obj = json.loads(line)
            n = int(obj.get("n"))
            msg = str(obj.get("message"))
        except Exception as e:
            raise ValueError(f"Invalid JSON: {e}")

        if not (1 <= n <= MAX_N):
            raise ValueError(f"'n' must be between 1 and {MAX_N}")
        return EchoRequest(n, msg)


class ClientHandler(threading.Thread):
    def __init__(self, conn: socket.socket, addr: Tuple[str, int]):
        super().__init__(daemon=True)
        self.conn = conn
        self.addr = addr

    def run(self):
        try:
            self.conn.settimeout(RECV_TIMEOUT)
            f = self.conn.makefile(mode="r", encoding=ENCODING, newline="\n")
            w = self.conn.makefile(mode="w", encoding=ENCODING, newline="\n")

            while True:
                line = f.readline()
                if not line:  # client closed
                    break
                line = line.strip()
                if not line:
                    continue

                try:
                    req = EchoRequest.from_json_line(line)
                    for _ in range(req.n):
                        w.write(req.message + "\n")
                    w.flush()
                except ValueError as ve:
                    w.write(f"ERROR: {ve}\n")
                    w.flush()
        except socket.timeout:
            # idle connection; just close
            pass
        except Exception as e:
            print(f"[!] Error handling {self.addr}: {e}")
        finally:
            try:
                self.conn.close()
            except Exception:
                pass
            print(f"[-] Disconnected: {self.addr}")


class EchoServer:
    def __init__(self, host: str, port: int, backlog: int = 100):
        self.host = host
        self.port = port
        self.backlog = backlog
        self.sock: Optional[socket.socket] = None

    def start(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # 빠른 재시작을 위해 SO_REUSEADDR
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((self.host, self.port))
        self.sock.listen(self.backlog)
        print(f"[+] EchoServer listening on {self.host}:{self.port}")

        try:
            while True:
                conn, addr = self.sock.accept()
                print(f"[+] Connected: {addr}")
                handler = ClientHandler(conn, addr)
                handler.start()
        except KeyboardInterrupt:
            print("\n[!] KeyboardInterrupt: shutting down...")
        finally:
            if self.sock:
                self.sock.close()


def main():
    parser = argparse.ArgumentParser(description="N-Echo TCP Server (OOP)")
    parser.add_argument("--host", default="0.0.0.0", help="Bind address (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=50007, help="Port (default: 50007)")
    args = parser.parse_args()
    EchoServer(args.host, args.port).start()


if __name__ == "__main__":
    main()
    server = EchoServer("0.0.0.0", 50007)
    server.start()