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

import json, os
events = [
    {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
    {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
    {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
    {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
    {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
]

# (1) 한글이 보이게, 들여쓰기 2로 저장
with open(_output / "today.json", "w", encoding="utf-8") as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

# (2) 다시 읽기
with open(_output / "today.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(type(loaded), len(loaded), "건")

# (3) 첫 이벤트의 위치·유형, 마지막 이벤트 신뢰도와 자료형
print(loaded[0]["위치"], loaded[0]["유형"])
print(loaded[-1]["신뢰도"], type(loaded[-1]["신뢰도"]))

# (4) 하루 묶음으로 저장 : {"date", "count", "events"}
day = {"date": "2026-12-03", "count": len(loaded), "events": loaded}
with open(_output / "day_20261203.json", "w", encoding="utf-8") as f:
    json.dump(day, f, ensure_ascii=False, indent=2)
print("저장:", list(day.keys()))