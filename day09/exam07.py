# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)
import shutil
if not Path("data").exists():
    shutil.copytree(_file.parents[1] / "inputs", "data")

from datetime import datetime
from time import clock_getres
FMT = "%Y-%m-%d %H:%M:%S"
def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

events = []
with open("data/control_log.txt", "r", encoding="utf-8") as f:
    for line in f:
        try:
            events.append(parse_line(line))
        except (IndexError, ValueError):
            continue

# (1) 문자열 시각 → datetime
for e in events:
    e["dt"] = datetime.strptime(e["발생시각"], FMT)
warns = [e for e in events if e["수준"] == "WARN"]

# (2) 09:00~10:00 WARN 개수
start, end = datetime(2026, 12, 3, 9, 0), datetime(2026, 12, 3, 10, 0)
n = 0
for e in warns:
    if start <= e["dt"] < end:
        n += 1
print("09시대 WARN:", n, "건")

# (3) 시간대별 WARN
by_hour = {}
for e in warns:
    h = e["dt"].hour
    by_hour[h] = by_hour.get(h, 0) + 1
print("시간대별:", by_hour)

# (4) WARN 사이 가장 긴 공백
longest, at = 0, None
for i in range(1, len(warns)):
    gap = (warns[i]["dt"] - warns[i - 1]["dt"]).total_seconds() / 60
    if gap > longest:
        longest = gap
        at = warns[i - 1]["dt"]
print(f"가장 긴 공백: {longest:.0f}분 ({at.strftime('%H:%M')} 이후)")
