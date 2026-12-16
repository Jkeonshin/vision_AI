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

# 예시 CSV의 잘못된 점수를 별도로 기록하고 정상 행만 집계한다.
import csv
from pathlib import Path

def load_valid(path):
    valid, errors = [], []
    with open(path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                row["점수"] = int(row["점수"])
                valid.append(row)
            except ValueError:
                errors.append(f"{row['시각']} 점수 오류: {row['점수']!r}")
    return valid, errors

def make_report(valid, errors):
    counts = {}
    for row in valid:
        zone = row["구역"]
        counts[zone] = counts.get(zone, 0) + 1
    high = [r["시각"] + " " + r["구역"] for r in valid if r["점수"] >= 70]
    mean = sum(r["점수"] for r in valid)/len(valid) if valid else None
    return [f"정상 처리 {len(valid)}건 / 오류 {len(errors)}건",
            f"구역별 {counts}", f"평균 점수: {mean}", f"70점 이상 {high}"] + errors

report = make_report(*load_valid("data/raw_log.csv"))
Path("reports").mkdir(exist_ok=True)
Path("reports/report_20261203.txt").write_text("\n".join(report), encoding="utf-8")
print(*report, sep="\n")
