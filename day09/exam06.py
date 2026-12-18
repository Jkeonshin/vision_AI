# 문제  관제 로그에서 깨진 줄 번호를 찾고 수준별 건수와 처리율을 계산한다.
from pathlib import Path  # 실행한 위치가 달라도 로그 파일을 찾는다.


def parse_line(line):
    parts = line.strip().split()  # 앞뒤 공백을 없애고 공백 기준으로 나눈다.
    return {
        "발생시각": parts[0] + " " + parts[1],  # 날짜와 시간을 합친다.
        "수준": parts[2],                       # INFO, WARN, ERROR
        "위치": parts[3],                       # 이벤트가 발생한 구역
        "유형": parts[4],                       # 헬멧미착용 등 이벤트 종류
        "신뢰도": float(parts[5])               # 숫자로 변환한다. N/A는 ValueError가 난다.
    }


def parse_file(path):
    events, bad = [], []  # 정상 이벤트와 깨진 줄 번호를 따로 보관한다.
    num = 0

    with open(path, "r", encoding="utf-8-sig") as f:
        for line in f:
            num += 1  # 빈 줄과 주석도 원본의 줄 번호에 포함한다.
            if not line.strip() or line.startswith("#"):
                continue  # 빈 줄과 주석은 처리율 계산에서 제외한다.

            try:
                events.append(parse_line(line))  # 정상 변환한 기록만 추가한다.
            except (IndexError, ValueError):  # 항목 부족 또는 숫자 변환 실패
                bad.append(num)  # 문제가 있는 원본 줄 번호를 저장한다.

    return events, bad


# 실습 파일이 work/day09에 있으면 work/data에서 원본을 읽는다.
root = Path(__file__).resolve().parent
if root.name == "day09":
    root = root.parent

events, bad = parse_file(root / "data/control_log.txt")
print("처리", len(events), "건 / 깨진 줄 번호:", bad)

levels = {}
for e in events:
    levels[e["수준"]] = levels.get(e["수준"], 0) + 1  # 처음 나온 수준은 0부터 센다.
print("수준별:", levels)

total = len(events) + len(bad)  # 주석과 빈 줄을 뺀 검사 대상 수
if total:
    rate = len(events) / total * 100  # 26 ÷ 29 × 100
    print(f"처리율: {rate:.0f}%")  # 소수점 없이 반올림한다.
else:
    print("처리율: 계산할 기록 없음")  # 0으로 나누는 오류를 막는다.
