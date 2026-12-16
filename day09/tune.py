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

import json
from pathlib import Path

# 매번 원본을 다시 읽어 수정본과 분리한다.
source = Path("data/config.json")
config = json.loads(source.read_text(encoding="utf-8"))
zones = config["zones"]
zones["A구역"]["min_confidence"] = 0.75
zones["C구역"]["cameras"].append("CAM07")
zones["E구역"] = dict(name="폐기물장", risk="하", min_confidence=0.7,
                     max_stay_min=90, cameras=["CAM08"])
target = _output / "config_tuned.json"
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
for path in (source, target):
    z = json.loads(path.read_text(encoding="utf-8"))["zones"]
    print(path, len(z), z["A구역"]["min_confidence"], z["C구역"]["cameras"])
