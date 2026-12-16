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

# [예시 데이터]
# 입력: [{"수준": "WARN", "위치": "A구역", "신뢰도": 0.91},
#        {"수준": "INFO", "위치": "A구역", "신뢰도": 1.0},
#        {"수준": "WARN", "위치": "B구역", "신뢰도": 0.72}]
# filter_events(입력, zone="A구역")
#   → [{"수준": "WARN", "위치": "A구역", "신뢰도": 0.91}]
#     INFO는 수준이 달라 빠지고, B구역은 구역이 달라 빠진다.
#
# [control_log.txt 기대 건수]
# filter_events(events)                → WARN 15
# filter_events(events, zone="A구역")  → 6
# filter_events(events, min_conf=0.9)  → 6
# filter_events(events, level="ERROR") → 2
#
# [단계 분해]
# Step 1) 결과 리스트 result를 만든다.
# Step 2) 수준이 level과 다르면 건너뛴다. level을 안 주면 "WARN".
# Step 3) zone이 주어졌는데 위치가 그 구역이 아니면 건너뛴다.
# Step 4) min_conf가 주어졌는데 신뢰도가 그보다 작으면 건너뛴다.
# Step 5) 남은 이벤트를 result에 담아 result를 돌려준다.
#
# [빈칸 추론]
# - 경계값: 신뢰도가 min_conf와 같으면 포함한다.
#   0.90은 min_conf=0.9에 들어가므로 "0.9 이상"이 6건이 된다.
# - zone을 안 주면 구역으로 거르지 않고 모든 구역을 남긴다.

def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

def filter_events(events, level="WARN", zone=None, min_conf=None):
    # Step 1) 결과 리스트를 만든다.
    result = []
    for event in events:
        # Step 2) 수준이 level과 다르면 건너뛴다.
        if event["수준"] != level:
            continue
        # Step 3) zone이 주어졌는데 위치가 그 구역이 아니면 건너뛴다.
        if zone is not None and event["위치"] != zone:
            continue
        # Step 4) min_conf가 주어졌는데 신뢰도가 그보다 작으면 건너뛴다.
        #         같으면 포함한다.
        if min_conf is not None and event["신뢰도"] < min_conf:
            continue
        # Step 5) 남은 이벤트를 결과에 담는다.
        result.append(event)
    return result


events = []
with open("data/control_log.txt", "r", encoding="utf-8") as f:
    for line in f:
        try:
            events.append(parse_line(line))
        except (IndexError, ValueError):
            continue
print("WARN 전체:", len(filter_events(events)))
print("A구역 WARN:", len(filter_events(events, zone="A구역")))
print("신뢰도 0.9 이상:", [e["발생시각"][11:16] for e in filter_events(events, min_conf=0.9)])
print("ERROR:", len(filter_events(events, level="ERROR")))