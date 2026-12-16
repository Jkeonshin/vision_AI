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
import shutil
if not Path("data").exists():
    shutil.copytree(_file.parents[1] / "inputs", "data")

import csv, json, os

# (1) CSV → 딕셔너리 리스트 → JSON (신뢰도는 숫자로)
with open("data/standard_events.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["신뢰도"] = float(r["신뢰도"])
with open(_output / "standard_events.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)

# (2) JSON → CSV (다시 표로)
with open(_output / "standard_events.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open(_output / "back_to.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

# (3) 비교 : 건수, 첫 행, 신뢰도 자료형
with open(_output / "back_to.csv", "r", encoding="utf-8") as f:
    back = list(csv.DictReader(f))
print("CSV", len(rows), "→ JSON", len(data), "→ CSV", len(back))
print("첫 행 같은가?", back[0]["발생시각"] == rows[0]["발생시각"])
print("신뢰도 자료형: JSON", type(data[0]["신뢰도"]), "/ CSV", type(back[0]["신뢰도"]))

# (4) 파일 크기 비교 (바이트)
print("크기: CSV", os.path.getsize("data/standard_events.csv"), "/ JSON", os.path.getsize(_output / "standard_events.json"))
