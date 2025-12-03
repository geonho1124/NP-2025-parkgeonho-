import telnetlib
from datetime import datetime, timezone
from typing import Optional

class TimeClient:
    MONTH_ABBR = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    WEEK_ABBR  = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

    def __init__(self, host: str, port: int, encoding: str = "utf-8"):
        self.host = host
        self.port = port
        self.enc  = encoding

    def parse_server_time(self, s: str) -> Optional[datetime]:
        s = s.strip()
        try:
            return datetime.fromisoformat(s)
        except Exception:
            fmts = [
                "%Y-%m-%d %H:%M:%S%z",
                "%a %b %d %H:%M:%S %Y",
                "%a, %d %b %Y %H:%M:%S %z",
            ]
            for fmt in fmts:
                try:
                    return datetime.strptime(s, fmt)
                except Exception:
                    continue
        return None

    def format_target(self, dt: datetime) -> str:
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc).astimezone()
        y, m, d = dt.year, self.MONTH_ABBR[dt.month - 1], dt.day
        w, hms = self.WEEK_ABBR[dt.weekday()], dt.strftime("%H:%M:%S")
        return f"{y} {m} {d} ({w}) {hms}"

    def get_time(self):
        with telnetlib.Telnet(self.host, self.port, timeout=5) as tn:
            raw = tn.read_until(b"\n", timeout=3).decode(self.enc, errors="replace").strip()
            dt = self.parse_server_time(raw)
            if dt is None:
                print(f"[원문] {raw}")
                print("[!] 서버 시간이 예상 포맷이 아니라 변환 실패")
            else:
                print(self.format_target(dt))

if __name__ == "__main__":
    client = TimeClient("172.30.137.63", 50001)
    client.get_time()