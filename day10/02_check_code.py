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

def filter_events(events, zone=None, min_conf=0.0, level="WARN"):
    # 구역을 생략하면 모든 구역을 검사하고 경계값은 포함한다.
    return [e for e in events if e["level"] == level
            and (zone is None or e["zone"] == zone) and e["conf"] >= min_conf]

events = []
with open("data/filter_log.txt", encoding="utf-8") as f:
    for line in f:
        if len(line.split()) != 6:
            continue
        date, time, level, zone, kind, conf = line.split()
        events.append(dict(time=time, level=level, zone=zone, kind=kind, conf=float(conf)))
for options in [{}, {"zone":"A구역"}, {"min_conf":0.9}, {"level":"ERROR"}]:
    print(options, len(filter_events(events, **options)), "건")
