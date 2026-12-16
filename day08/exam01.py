# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import math

# (1) 두 점 사이 거리
def distance(x1, y1, x2, y2):
    return math.sqrt((x2-x1) ** 2 + (y2-y1) ** 2)

# (2) 설비 중심에서 반경 radius 안이면 위험 : (위험 여부, 거리) 반환
def in_danger(worker, center, radius=150):
    d = distance(worker[0], worker[1], center[0], center[1])
    return d <= radius, d

center = (400, 300)
workers = {"김안전": (420, 350), "이작업": (700, 300), "박관리": (300, 200)}
for name, pos in workers.items():
    danger, d = in_danger(pos, center)
    status = "위험" if danger else "안전"
    print(f"{name}: 거리 {d:.1f} → {status}")

# (3) 통로 230m를 카메라 한 대가 40m씩 맡으면 몇 대?
print(f"필요 카메라: {math.ceil(230/40)}대")