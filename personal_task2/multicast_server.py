import socket
import time

MCAST_GRP = '224.1.1.1'
MCAST_PORT = 50005
ENC = 'utf-8'

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

ttl = 1
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

print(f"[+] Multicast Server started: {MCAST_GRP}:{MCAST_PORT}")

while True:
    msg = "Hello Multicast Receivers!"
    sock.sendto(msg.encode(ENC), (MCAST_GRP, MCAST_PORT))
    print(f"[>] Sent: {msg}")
    time.sleep(2)