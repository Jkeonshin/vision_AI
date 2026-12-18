# 12월 9일 실습 ⑩ — 표준 이벤트 5건을 CSV에 저장하고 다시 읽어 분석한다.
import csv, os

# Cursor에서 실행한 위치와 관계없이 공용 data 아래 실습 폴더에 저장한다.
from pathlib import Path
work = Path(__file__).resolve().parents[1]
data = work.parent / "data"
if not data.is_dir():
    data = work / "data"
folder = data / "events" / "day08" / "exam10"
os.makedirs(folder, exist_ok=True)
PATH = folder / "standard.csv"

# CSV의 열 이름과 저장 순서를 지정한다.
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
    writer = csv.DictWriter(f, fieldnames=FIELDS)  # 열 순서를 FIELDS에 맞춘다.
    writer.writeheader()  # 첫 줄에 열 이름을 쓴다.
    writer.writerows(events)  # 이벤트 5건을 한 번에 저장한다.

# (2) DictReader로 읽어 전체 출력
with open(PATH, "r", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))  # 각 행을 딕셔너리로 읽어 리스트에 담는다.

for r in rows:
    # 날짜와 공백을 제외하고 시각만 출력한다.
    print(r["발생시각"][11:], r["위치"], r["유형"], r["심각도"])

# (3) 심각도가 상인 유형만 골라낸다.
high = [r["유형"] for r in rows if r["심각도"] == "상"]
print("상 등급:", high)

# 전체 이벤트를 위치별로 센다.
counts = {}
for r in rows:
    counts[r["위치"]] = counts.get(r["위치"], 0) + 1  # 처음 본 구역은 0부터 시작한다.
print("위치별:", counts)

# (4) CSV에서 읽은 신뢰도는 문자열이므로 실수로 변환해 평균을 구한다.
avg = sum([float(r["신뢰도"]) for r in rows]) / len(rows)
print(f"평균 신뢰도: {avg:.2f}")  # 소수점 아래 두 자리까지 표시한다.
