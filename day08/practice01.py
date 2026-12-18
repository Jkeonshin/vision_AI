# 문제  09:00부터 3~20분 간격으로 이벤트 10건을 생성하고 CSV로 저장한 뒤 다시 읽는다.
import csv, os, random
from datetime import datetime, timedelta

random.seed(2026)  # 난수 생성 순서를 고정해 같은 결과를 재현한다.
ZONES = ["A구역", "B구역", "C구역"]
TYPES = ["헬멧미착용", "조끼미착용", "위험구역침범", "정상"]
FIELDS = ["발생시각", "위치", "유형", "점수"]  # CSV에 기록할 열 순서
start = datetime(2026, 12, 3, 9, 0)  # 첫 이벤트를 만들기 전 기준 시각


# ① 주어진 시각에 발생한 이벤트 한 건을 딕셔너리로 만든다.
def make_event(t):
    kind = random.choice(TYPES)  # 유형부터 뽑아 점수 범위를 결정한다.
    if kind == "정상":
        score = random.randint(0, 40)
    else:
        score = random.randint(50, 100)

    return {
        "발생시각": t.strftime("%Y-%m-%d %H:%M"),  # 초를 뺀 날짜와 시각
        "위치": random.choice(ZONES),
        "유형": kind,
        "점수": score
    }


# ② 직전 시각에 무작위 간격을 더하면서 n건을 만든다.
def generate(n, start):
    events = []
    t = start  # 기준 시각은 파일명에도 쓰므로 따로 보관한다.
    for _ in range(n):
        t += timedelta(minutes=random.randint(3, 20))
        events.append(make_event(t))  # 갱신한 시각으로 한 건씩 추가한다.
    return events


# ③ 저장 폴더를 만들고 기준 날짜로 파일명을 정한다.
events = generate(10, start)
# Cursor 프로젝트에서는 기존 공용 data 폴더에 실습별로 저장한다.
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = os.path.join(os.path.dirname(base), "data")
if not os.path.isdir(data):
    data = os.path.join(base, "data")
folder = os.path.join(data, "events", "day08", "practice01")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "sim_" + start.strftime("%Y%m%d") + ".csv")

# ④ 첫 줄에는 열 이름을, 그 아래에는 이벤트 10건을 쓴다.
with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(events)

# ⑤ 저장한 CSV를 다시 열어 실제 파일 내용을 확인한다.
with open(path, "r", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))  # 각 행을 열 이름으로 조회할 수 있다.

print(f"{len(rows)}건 저장 → {path}")
for row in rows[:3]:  # 처음 세 건만 출력한다.
    print(" ", row["발생시각"], row["위치"], row["유형"], row["점수"])
print("마지막 이벤트:", rows[-1]["발생시각"])  # -1은 마지막 행이다.
