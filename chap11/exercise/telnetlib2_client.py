import telnetlib
from datetime import datetime, timezone
from typing import Optional

HOST = "172.30.137.63"  # ← Ubuntu 서버 IP
PORT = 50001            # ← Time 서버 포트
ENC  = "utf-8"

# 윈도우/리눅스 모두에서 동일한 서식 출력을 위해 수동 포맷(월/요일 약어 직접 구성)
MONTH_ABBR = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
WEEK_ABBR  = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

def parse_server_time(s: str) -> Optional[datetime]:
    s = s.strip()
    # 1) ISO-8601 (예: 2025-11-05T13:22:10+09:00)
    try:
        return datetime.fromisoformat(s)
    except Exception:
        pass
    # 2) 일반적인 포맷 폴백들 (필요 시 추가)
    fmts = [
        "%Y-%m-%d %H:%M:%S%z",
        "%a %b %d %H:%M:%S %Y",       # e.g., Wed Nov 05 13:22:10 2025
        "%a, %d %b %Y %H:%M:%S %z",   # RFC2822 스타일
    ]
    for fmt in fmts:
        try:
            return datetime.strptime(s, fmt)
        except Exception:
            continue
    return None

def format_target(dt: datetime) -> str:
    # 타임존 없으면 로컬로 가정
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc).astimezone()
    # 원하는 출력: "2019 Feb 2 (Sat) 14:24:35"
    year = dt.year
    mon  = MONTH_ABBR[dt.month - 1]
    day  = dt.day                      # 앞 0 없이
    w    = WEEK_ABBR[dt.weekday()]     # 0=Mon … 6=Sun
    hms  = dt.strftime("%H:%M:%S")
    return f"{year} {mon} {day} ({w}) {hms}"

def main():
    with telnetlib.Telnet(HOST, PORT, timeout=5) as tn:
        raw = tn.read_until(b"\n", timeout=3).decode(ENC, errors="replace").strip()
        dt  = parse_server_time(raw)
        if dt is None:
            print(f"[원문] {raw}")
            print("[!] 서버 시간이 예상 포맷이 아니라 변환 실패")
        else:
            print(format_target(dt))

if __name__ == "__main__":
    main()