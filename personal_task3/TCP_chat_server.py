import socket
import threading

class MultiChatServer:
    def __init__(self, host="", port=2500):
        self.host = host
        self.port = port
        self.clients = []  # 접속한 클라이언트 소켓 리스트
        self.lock = threading.Lock()

        # 서버 소켓 생성
        self.server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_sock.bind((self.host, self.port))
        self.server_sock.listen(5)

        print(f"[SERVER] Chat server started on {self.host}:{self.port}")

    def accept_clients(self):
        """새 클라이언트 접속을 계속 받는 메인 루프 (메인 스레드 역할)"""
        try:
            while True:
                client_sock, addr = self.server_sock.accept()
                print(f"[SERVER] New client connected: {addr}")

                # 클라이언트 리스트에 추가
                with self.lock:
                    self.clients.append(client_sock)

                # 클라이언트용 서브 스레드 생성
                t = threading.Thread(
                    target=self.receive_messages,
                    args=(client_sock, addr),
                    daemon=True,
                )
                t.start()
        except KeyboardInterrupt:
            print("\n[SERVER] KeyboardInterrupt: shutting down...")
        finally:
            self.server_sock.close()

    def receive_messages(self, client_sock, addr):
        """각 클라이언트와 1:1로 통신하는 서브 스레드 함수"""
        while True:
            try:
                data = client_sock.recv(1024)
            except ConnectionResetError:
                data = b""

            if not data:
                # 클라이언트 종료 처리
                print(f"[SERVER] Client disconnected: {addr}")
                with self.lock:
                    if client_sock in self.clients:
                        self.clients.remove(client_sock)
                client_sock.close()
                break

            msg = data.decode("utf-8")
            print(f"[RECV] {addr}: {msg}")

            # 모든 클라이언트에게 브로드캐스트
            self.send_all_clients(data, sender_sock=client_sock)

    def send_all_clients(self, data, sender_sock=None):
        """모든 클라이언트에게 메시지 전송 (브로드캐스트)"""
        with self.lock:
            # 여기서는 보낸 사람에게도 다시 보내도록 설정 (원하면 if c != sender_sock: 로 제외 가능)
            for c in list(self.clients):
                try:
                    c.send(data)
                except:
                    # 전송 실패하면 리스트에서 제거
                    self.clients.remove(c)
                    c.close()


if __name__ == "__main__":
    server = MultiChatServer(host="0.0.0.0", port=2500)
    server.accept_clients()