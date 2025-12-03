import socket

HOST = 'localhost'
PORT = 2500
BUFSIZE = 1024

# TCP 소켓 생성
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 서버에 연결
sock.connect((HOST, PORT))
print("Connected to server.")

while True:
    msg = input("보낼 숫자(1~10, 종료:q): ").strip()

    if msg.lower() == 'q':
        print("클라이언트 종료.")
        break

    # 서버로 숫자 전송
    sock.send(msg.encode())

    # 서버로부터 응답 수신
    data = sock.recv(BUFSIZE)
    if not data:
        print("서버와의 연결이 끊어졌습니다.")
        break

    print("서버 응답:", data.decode())

# 소켓 종료
sock.close()