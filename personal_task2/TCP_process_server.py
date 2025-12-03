import socket

# 1~10 숫자를 영어로 매핑하는 테이블
table = {
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine',
    '10': 'ten'
}

HOST = ''          # 모든 인터페이스에서 접속 허용
PORT = 2500

# TCP 소켓 생성 (AF_INET, SOCK_STREAM이 기본)
s = socket.socket()

# 주소와 포트 바인딩
s.bind((HOST, PORT))

# 클라이언트 접속 대기 (동시에 1개까지만 허용)
s.listen(1)
print('Waiting for client...')

# 한 클라이언트 연결 수락
c_socket, c_addr = s.accept()
print("Connection from", c_addr)

# 클라이언트와 계속 통신
while True:
    # 클라이언트가 보낸 데이터 수신 (최대 1024바이트)
    data = c_socket.recv(1024).decode().strip()
    if not data:      # 빈 데이터면 연결 종료
        print("Client disconnected.")
        break

    print("Received:", data)

    try:
        # 딕셔너리에서 영어 단어 찾기
        resp = table[data]
    except KeyError:
        # 범위 밖이거나 잘못된 값
        resp = 'Try again'

    # 응답 전송
    c_socket.send(resp.encode())

# 소켓 닫기
c_socket.close()
s.close()