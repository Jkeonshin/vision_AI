# 12월 9일 실습 ⑨ — 구역별 점검 결과를 CSV로 저장하고 70점 이상만 출력한다.
import csv, os

# Cursor에서 실행한 위치와 관계없이 공용 data 아래 실습 폴더에 저장한다.
from pathlib import Path
work = Path(__file__).resolve().parents[1]
data = work.parent / "data"
if not data.is_dir():
    data = work / "data"
folder = data / "events" / "day08" / "exam09"
os.makedirs(folder, exist_ok=True)
PATH = folder / "zone_check.csv"

# (1) 헤더와 점검 기록 3행을 저장한다.
rows = [
    ["구역", "점검자", "점수"],  # 첫 행은 열 이름이다.
    ["A구역", "김안전", "78"],
    ["B구역", "이작업", "92"],
    ["C구역", "박관리", "65"]
]

# "w"는 기존 내용을 덮어쓴다. 줄바꿈은 csv 모듈이 처리한다.
with open(PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)  # CSV에 쓸 객체를 만든다.
    writer.writerows(rows)  # 여러 행을 한 번에 저장한다.

# (2) "a" 모드로 기존 파일 끝에 한 행을 추가한다.
with open(PATH, "a", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["D구역", "최작업", "85"])  # 한 행만 추가한다.

# (3) CSV를 다시 읽어 70점 이상인 기록만 출력한다.
with open(PATH, "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)  # 한 행씩 리스트로 읽는다.
    header = next(reader)  # 첫 행을 꺼내 두면 반복문은 A구역부터 시작한다.

    for row in reader:
        # row[0]은 구역, row[1]은 점검자, row[2]는 점수다.
        if int(row[2]) >= 70:  # 문자열 점수를 정수로 바꿔 비교한다.
            print(f"{row[0]} {row[1]} {row[2]}점")
