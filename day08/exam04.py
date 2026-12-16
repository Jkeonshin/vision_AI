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

import os

# (1) 오늘 쓸 폴더 3개 만들기
for folder in [_output, _data / "snapshots" / _file.parent.name / _file.stem, "reports"]:
    os.makedirs(folder, exist_ok=True)
    print(folder, "준비:", os.path.exists(folder))

# (2) 날짜별 이벤트 파일 경로
day = "20261203"
path = os.path.join(_output, "events_" + day + ".csv" )
print("경로:", path)
print("이미 있나?", os.path.exists(path))

# (3) 스냅샷 이름에서 확장자 분리 → 이미지만
for name in ["snap_001.jpg", "snap_002.png", "memo.txt"]:
    stem, ext = os.path.splitext(name)
    if ext in (".jpg", ".png"):
        print("  이미지:", stem)