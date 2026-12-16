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
PATH = _output / "zone_check.csv"

# (1) 헤더 + 3행 저장
rows = [["구역", "점검자", "점수"],
        ["A구역", "김안전", "78"],
        ["B구역", "이작업", "92"],
        ["C구역", "박관리", "65"]]
with open(PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# (2) 한 행 이어 쓰기 (a 모드 + writerow)
with open(PATH, "a", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["D구역", "최작업", "85"])

# (3) 읽어서 70점 이상만 (점수는 문자열로 읽힌다)
with open(PATH, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if int(row[2]) >= 70:
            print(f"{row[0]} {row[1]} {row[2]}점")
