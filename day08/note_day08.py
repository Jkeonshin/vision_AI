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

from datetime import datetime
from pathlib import Path
import event_store as store

folder = Path("safety_note/day08")
folder.mkdir(parents=True, exist_ok=True)
path = _output / "events.csv"
# 오전 파일을 만든 뒤 오후 기록만 이어 쓴다.
for hour, seed, mode in [(9, 1, "w"), (13, 2, "a")]:
    batch = store.make_events(6, datetime(2026, 12, 3, hour), seed)
    store.save_events(path, batch, mode)
summary = store.daily_summary(store.load_events(path))
text = "\n".join(f"{key}: {value}" for key, value in summary.items())
(folder / "summary_20261203.txt").write_text(text, encoding="utf-8")
print(text)
