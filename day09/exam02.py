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

import json
with open("data/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
print("현장:", config["site"])

# (1) 구역별 이름·위험도·카메라 수
for zone, info in config["zones"].items():
    print(f"{zone} {info['name']} 위험도 {info['risk']} 카메라 {len(info['cameras'])}대")

# (2) 위험도 "상" 구역의 카메라 모으기
cams = []
for zone, info in config["zones"].items():
    if info["risk"] == "상":
        cams = cams + info["cameras"]
print("상 구역 카메라:", cams)

# (3) 이벤트 신뢰도를 구역 기준과 비교
events = [("A구역", 0.78), ("B구역", 0.78), ("D구역", 0.90), ("E구역", 0.95)]
for zone, conf in events:
    info = config["zones"].get(zone)
    if info is None :
        print(f"{zone}: 설정 없음")
    elif conf >= info["min_confidence"]:
        print(f"{zone} {conf}: 경보")
    else:
        print(f"{zone} {conf}: 보류 (기준 {info['min_confidence']})")

# (4) 알림 받을 사람
print("알림:", ", ".join(config["alert"]["notify"]))