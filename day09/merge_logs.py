# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

_data = _file.parent / "data"

# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "events" / _file.stem
_output.mkdir(parents=True, exist_ok=True)
import shutil
if not Path("data").exists():
    shutil.copytree(_file.parents[1] / "inputs", "data")

import os, json
from pathlib import Path
from collections import Counter

folder = Path("data/logs")
events, counts = [], Counter()
for name in sorted(os.listdir(folder)):
    if not name.endswith(".log"):
        continue
    before = len(events)
    with (folder/name).open(encoding="utf-8") as f:
        for line in f:
            try:
                date, time, level, zone, kind, conf = line.split()
                events.append(dict(발생시각=date+" "+time, 수준=level, 위치=zone,
                                   유형=kind, 신뢰도=float(conf)))
            except ValueError:
                continue
            counts[date] += int(level == "WARN")
    print(name, len(events)-before, "건")
print("총", len(events), "건 / 날짜별 WARN", dict(counts))
(_output / "events_all.json").write_text(
    json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8")
