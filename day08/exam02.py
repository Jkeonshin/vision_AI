# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import random
random.seed(7)

# (1) 작업자 5명의 위험 점수 (0~100)
names = ["김안전", "이작업", "박관리", "정안전", "최현장"]
scores = {}
for name in names:
    scores[name] = random.randint(0, 100)
print(scores)

# (2) 오늘 순찰할 구역 2곳 (겹치지 않게)
zones = ["A구역", "B구역", "C구역", "D구역"]
print("순찰:", random.sample(zones, 2))

# (3) 프레임 10장 감지 결과 : 30% 확률로 X
frames = ""
for i in range(10):
    if random.random() < 0.3:
        frames += "X"
    else:
        frames += "O"
print("감지:", frames, "/ 위반", frames.count("X"))