import socket
import threading
import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox

class ChatClient:
    def __init__(self, host="127.0.0.1", port=2500):
        self.host = host
        self.port = port
        self.sock = None

        # Tkinter 루트 윈도우
        self.root = tk.Tk()
        self.root.title("TCP Multi Chat Client")

        # GUI 구성
        self.build_gui()

        # 소켓 연결
        self.initialize_socket()

        # 수신 스레드 시작
        self.listen_thread()

        # 창 닫기 이벤트 처리
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # ---------------- 소켓 초기화 ----------------
    def initialize_socket(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.host, self.port))
            self.append_message("[System] Connected to server.")
        except Exception as e:
            messagebox.showerror("Connection Error", f"서버에 연결할 수 없습니다.\n{e}")
            self.root.destroy()

    # ---------------- GUI 구성 ----------------
    def build_gui(self):
        # Frame 1: 사용자 이름
        frame1 = tk.Frame(self.root)
        frame1.pack(fill=tk.X, padx=5, pady=5)

        name_label = tk.Label(frame1, text="Name: ")
        name_label.pack(side=tk.LEFT)

        self.name_entry = tk.Entry(frame1)
        self.name_entry.pack(side=tk.LEFT, expand=True, fill=tk.X)
        self.name_entry.insert(0, "user")  # 기본 이름

        # Frame 2: 수신 메시지 라벨
        frame2 = tk.Frame(self.root)
        frame2.pack(fill=tk.X, padx=5, pady=(0, 2))

        recv_label = tk.Label(frame2, text="Chat Messages:")
        recv_label.pack(anchor="w")

        # Frame 3: 수신 메시지 창 (ScrolledText)
        frame3 = tk.Frame(self.root)
        frame3.pack(fill=tk.BOTH, padx=5, pady=(0, 5), expand=True)

        self.chat_area = scrolledtext.ScrolledText(
            frame3, wrap=tk.WORD, height=15, state="disabled"
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True)

        # Frame 4: 송신 메시지 라벨 + 전송 버튼
        frame4 = tk.Frame(self.root)
        frame4.pack(fill=tk.X, padx=5, pady=(0, 2))

        send_label = tk.Label(frame4, text="Message to send:")
        send_label.pack(side=tk.LEFT)

        send_btn = tk.Button(frame4, text="Send", width=10, command=self.send_chat)
        send_btn.pack(side=tk.RIGHT)

        # Frame 5: 송신 메시지 입력창
        frame5 = tk.Frame(self.root)
        frame5.pack(fill=tk.BOTH, padx=5, pady=(0, 5))

        self.send_text = scrolledtext.ScrolledText(frame5, wrap=tk.WORD, height=4)
        self.send_text.pack(fill=tk.BOTH, expand=True)

        # 엔터키로 전송
        self.send_text.bind("<Return>", self.send_chat_event)

    # ---------------- 메시지 전송 ----------------
    def send_chat_event(self, event):
        if event.state & 0x0001:  # Shift 눌린 상태
            return
        self.send_chat()
        return "break"  # 기본 엔터 동작(줄바꿈) 막기

    def send_chat(self):
        """[Send] 버튼 또는 Enter 눌렀을 때 실행되는 콜백"""
        if self.sock is None:
            return

        name = self.name_entry.get().strip()
        if name == "":
            name = "anonymous"

        msg = self.send_text.get("1.0", tk.END).strip()
        if msg == "":
            return

        full_msg = f"{name}: {msg}"
        try:
            self.sock.send(full_msg.encode("utf-8"))
        except Exception as e:
            messagebox.showerror("Send Error", f"메시지 전송 실패:\n{e}")
            return

        # 입력창 비우기
        self.send_text.delete("1.0", tk.END)

    # ---------------- 메시지 수신 ----------------
    def listen_thread(self):
        """서버로부터 메시지를 계속 수신하는 스레드 시작"""
        t = threading.Thread(
            target=self.receive_messages, args=(self.sock,), daemon=True
        )
        t.start()

    def receive_messages(self, sock):
        """서버로부터 수신한 메시지를 GUI에 표시 (서브 스레드)"""
        while True:
            try:
                data = sock.recv(1024)
            except OSError:
                # 소켓이 이미 닫혔을 때
                break

            if not data:
                # 서버가 닫혔을 때
                self.append_message("[System] Disconnected from server.")
                break

            msg = data.decode("utf-8")
            self.append_message(msg)

    # ---------------- 공용: 채팅창에 메시지 추가 ----------------
    def append_message(self, msg):
        """채팅창(수신 영역)에 문자열 한 줄 추가"""
        def _append():
            self.chat_area.config(state="normal")
            self.chat_area.insert(tk.END, msg + "\n")
            self.chat_area.see(tk.END)
            self.chat_area.config(state="disabled")

        self.root.after(0, _append)

    # ---------------- 창 닫기 처리 ----------------
    def on_close(self):
        try:
            if self.sock:
                self.sock.close()
        except:
            pass
        self.root.destroy()

    # ---------------- 실행 ----------------
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    client = ChatClient(host="127.0.0.1", port=2500)
    client.run()