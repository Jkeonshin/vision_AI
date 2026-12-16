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

import csv

def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def count_entries_by_zone(rows):
    # 구역 이름 → 입장 건수. 입장이 없는 구역은 키로 만들지 않는다.
    counts = {}
    for row in rows:
        # 퇴장(OUT)은 붐빔 집계에서 제외한다.
        if row["방향"] != "IN":
            continue
        zone = row["구역"]
        # 처음 보는 구역은 0부터 시작해 1을 더한다.
        counts[zone] = counts.get(zone, 0) + 1
    # 구역 이름 오름차순. dict는 넣은 순서를 유지한다.
    counts = dict(sorted(counts.items()))
    # 건수가 같으면 위에서 정렬한 순서상 앞 구역을 고른다.
    # 입장이 한 건도 없으면 max가 ValueError를 낸다.
    top = max(counts, key=counts.get)
    return counts, top


rows = load_access("data/access_log.csv")
counts, top = count_entries_by_zone(rows)
print("구역별 입장:", counts)
print("가장 붐빈 구역:", top)
