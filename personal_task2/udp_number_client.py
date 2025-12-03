import socket
HOST, PORT, ENC = "172.30.137.63", 50021, "utf-8"

num = input("정수 입력: ").strip()
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as c:
    c.settimeout(3.0)
    c.sendto((num + "\n").encode(ENC), (HOST, PORT))
    data, _ = c.recvfrom(2048)
    print("[서버 응답]", data.decode(ENC).rstrip("\n"))