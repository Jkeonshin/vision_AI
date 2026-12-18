# 12월 10일 실습 ⑤ — 관제 로그를 조건별로 검색한다.
from pathlib import Path

# Cursor에서는 work/data, 실습 묶음에서는 코드 옆의 data 폴더를 사용한다.
root = Path(__file__).resolve().parent
if root.name == "day09":
    root = root.parent

with open(root / "data/control_log.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()  # 한 줄씩 리스트에 담아 네 번의 검색에 재사용한다.

# CASE A — 앞뒤에 공백이 있는 WARN을 검색한다.
warn = [l.strip() for l in lines if " WARN " in l]
print("A) WARN", len(warn), "줄")

# CASE B — 지게차근접 기록에서 시각과 구역만 출력한다.
forklift = [l for l in lines if "지게차근접" in l]
print("B) 지게차근접", len(forklift), "줄")
for l in forklift:
    # 공백으로 나누면 [0] 날짜, [1] 시각, [2] 수준, [3] 구역이다.
    print("  ", l.split()[1], l.split()[3])

# CASE C — 네 번째 칸이 D구역인 줄을 모은다.
d_zone = []
for l in lines:
    p = l.split()  # 공백을 기준으로 한 줄을 나눈다.
    if len(p) >= 4 and p[3] == "D구역":  # 네 칸 미만이면 p[3]을 읽지 않는다.
        d_zone.append(l.strip())  # 줄바꿈을 제거하고 저장한다.
print("C) D구역", len(d_zone), "줄")

# CASE D — 2026년 12월 3일의 ERROR 기록에서 시각과 구역을 출력한다.
err = [l for l in lines if l.startswith("2026-12-03") and " ERROR " in l]
for l in err:
    print("D) 장비 오류:", l.split()[1], l.split()[3])
