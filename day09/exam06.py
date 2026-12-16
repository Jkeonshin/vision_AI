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

def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

def parse_file(path):
    events, bad = [], []
    num = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            num += 1
            if not line.split() or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except (IndexError, ValueError):
                bad.append(num)
    return events, bad

events, bad = parse_file("data/control_log.txt")
print("처리", len(events), "건 / 깨진 줄 번호:", bad)

levels = {}
for e in events:
    levels[e["수준"]] = levels.get(e["수준"], 0) + 1
print("수준별:", levels)
rate = len(events) / (len(events) + len(bad)) * 100
print(f"처리율: {rate:.0f}%")