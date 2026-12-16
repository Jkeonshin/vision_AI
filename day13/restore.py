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

def image_path(name):
    path = _data / name
    if not path.is_file():
        path = _file.parents[1] / "inputs" / name
    return str(path)


# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "zones" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

import json
import cv2

config = {"camera":"camera01", "base_size":[320, 240],
          "zones":{"위험구역":[180,130,310,225], "통로":[0,103,170,205]}}
with open(_output / "zone_config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)
with open(_output / "zone_config.json", encoding="utf-8") as f:
    saved = json.load(f)
assert saved == config

def scale_box(box, base_size, image):
    h, w = image.shape[:2]
    sx, sy = w/base_size[0], h/base_size[1]
    x1, y1, x2, y2 = box
    return round(x1*sx), round(y1*sy), round(x2*sx), round(y2*sy)

original = cv2.imread(image_path("cctv_day.png"), cv2.IMREAD_GRAYSCALE)
reference = {}
for size in [(320,240), (640,480), (480,360)]:
    image = cv2.resize(original, size)
    for name, box in saved["zones"].items():
        coords = scale_box(box, saved["base_size"], image)
        x1,y1,x2,y2 = coords
        mean = image[y1:y2, x1:x2].mean()
        reference.setdefault(name, mean)
        result = "확인 필요" if abs(mean-reference[name]) >= 2 else "일치"
        print(size, name, coords, round(mean, 1), result)
