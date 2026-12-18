from datetime import datetime  # 문자열을 시간으로 바꿔 비교하고 뺄 때 사용한다.
from pathlib import Path       # 실행 위치와 관계없이 로그 파일을 찾는다.

FMT = "%Y-%m-%d %H:%M:%S"  # 연-월-일 시:분:초 형식
root = Path(__file__).resolve().parent
if root.name == "day09":
    root = root.parent  # Cursor 프로젝트에서는 work/data를 사용한다.


def parse_line(line):
    parts = line.strip().split()  # 공백을 기준으로 로그를 나눈다.
    return {
        "발생시각": parts[0] + " " + parts[1],  # 날짜와 시간을 합친다.
        "수준": parts[2],
        "위치": parts[3],
        "유형": parts[4],
        "신뢰도": float(parts[5])  # 숫자로 변환할 수 없는 N/A는 제외한다.
    }


events = []
with open(root / "data/control_log.txt", "r", encoding="utf-8-sig") as f:
    for line in f:
        if not line.strip() or line.lstrip().startswith("#"):
            continue  # 빈 줄과 주석을 건너뛴다.
        try:
            events.append(parse_line(line))
        except (IndexError, ValueError):
            continue  # 항목이 부족하거나 신뢰도가 잘못된 줄은 제외한다.

# (1) 문자열 시각 → datetime
for e in events:
    e["dt"] = datetime.strptime(e["발생시각"], FMT)  # 원래 문자열은 유지한다.
warns = [e for e in events if e["수준"] == "WARN"]
warns.sort(key=lambda e: e["dt"])  # 시간순으로 정렬해야 이웃한 두 경고를 비교할 수 있다.

# (2) 09:00 이상, 10:00 미만인 WARN 개수
start, end = datetime(2026, 12, 3, 9, 0), datetime(2026, 12, 3, 10, 0)
n = 0
for e in warns:
    if start <= e["dt"] < end:  # 10시 정각은 다음 시간대에 포함한다.
        n += 1
print("09시대 WARN:", n, "건")

# (3) 시간대별 WARN
by_hour = {}
for e in warns:
    h = e["dt"].hour  # 09:33:05에서 정수 9를 꺼낸다.
    by_hour[h] = by_hour.get(h, 0) + 1  # 첫 경고라면 0에서 시작한다.
print("시간대별:", by_hour)

# (4) 연속한 두 WARN 사이의 가장 긴 공백
longest, at = 0, None
for i in range(1, len(warns)):  # 두 번째 경고부터 직전 경고와 비교한다.
    gap = (warns[i]["dt"] - warns[i - 1]["dt"]).total_seconds() / 60
    if gap > longest:  # 초를 분으로 바꾼 뒤 최댓값을 갱신한다.
        longest = gap
        at = warns[i - 1]["dt"]  # 공백이 시작된 직전 경고 시각을 기억한다.

if at is not None:
    print(f"가장 긴 공백: {longest:.0f}분 ({at.strftime('%H:%M')} 이후)")
elif len(warns) >= 2:
    print("가장 긴 공백: 0분")  # 모든 경고가 같은 시각에 발생했다.
else:
    print("공백을 계산하려면 WARN이 2건 이상 필요합니다.")
