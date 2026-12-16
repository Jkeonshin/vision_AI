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

import csv, os
PATH = _output / "standard.csv"
FIELDS = ["발생시각", "위치", "유형", "심각도", "신뢰도", "스냅샷경로"]
events = [
    {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
    {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
    {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
    {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
    {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
]

# (1) DictWriter로 저장
with open(PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(events)

# (2) DictReader로 읽어 전체 출력
with open(PATH, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f)) #list
    #print(rows)
for r in rows:
    print(r["발생시각"][11:], r["위치"], r["유형"], r["심각도"])

# (3) 심각도 "상"만 / 위치별 건수
high = [r["유형"] for r in rows if r["심각도"] == "상"]
print("상 등급:", high)
counts = {}
for r in rows:
    counts[r["위치"]] = counts.get(r["위치"], 0 ) + 1
print("위치별:", counts)

# (4) 신뢰도는 문자열로 읽힌다 → float로 바꿔 평균
avg = sum([float(r["신뢰도"]) for r in rows]) / len(rows)
print(f"평균 신뢰도: {avg:.2f}")
