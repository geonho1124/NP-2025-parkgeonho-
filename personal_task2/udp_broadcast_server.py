import socket, time, datetime

PORT = 50022
ENC  = "utf-8"
BCAST_ADDR = "<broadcast>"

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    print(f"[+] UDP Broadcast sending to {BCAST_ADDR}:{PORT}")
    while True:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        msg = f"[broadcast] {now}\n"
        s.sendto(msg.encode(ENC), (BCAST_ADDR, PORT))
        time.sleep(2)