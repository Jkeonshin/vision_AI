# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 실행 위치와 관계없이 workspace/data를 찾는다.
_data = _file.parents[2] / "data"
if not _data.is_dir():  # work만 따로 복사한 경우
    _data = _file.parents[1] / "data"

# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "events" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

import csv
from pathlib import Path

FIELDS = ["시각", "구역", "유형", "점수"]
PATH = _output / "events.csv"

def append_event(path, event):
    # 열기 전에 빈 파일인지 확인해야 헤더가 중복되지 않는다.
    first = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if first:
            w.writeheader()
        w.writerow(event)

def load_events(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def count_header(path):
    return path.read_text(encoding="utf-8").splitlines().count(",".join(FIELDS))

# 실습용 세 건
new_events = [("09:00","A구역","헬멧미착용",72),
              ("09:05","B구역","조끼미착용",81), ("09:10","C구역","정상",10)]
print("저장 전", len(load_events(PATH)))
for row in new_events:
    append_event(PATH, dict(zip(FIELDS, row)))
rows = load_events(PATH)
print("저장 후", len(rows), "헤더", count_header(PATH), "줄")
counts = {}
for e in rows:
    if e["유형"] != "정상":
        z = e["구역"]
        counts[z] = counts.get(z, 0) + 1
print("구역별 위반 누적", counts)
