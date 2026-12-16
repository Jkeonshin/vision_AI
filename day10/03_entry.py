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

# 사번으로 작업자 정보를 찾아 입장 다섯 건을 확인한다.
import csv, json

with open("data/workers.json", encoding="utf-8") as f:
    workers = json.load(f)
with open("data/access_log.csv", encoding="utf-8") as f:
    rows = [row for row in csv.DictReader(f) if row["방향"] == "IN"]
for i, row in enumerate(rows[:5], 1):
    # CSV의 이름 열을 찾는 대신 사번을 작업자 정보와 연결한다.
    worker = workers[row["사번"]]
    print(f"{i}. {row['시각']} {worker['이름']} → {row['구역']}")
