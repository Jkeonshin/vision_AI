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

with open("data/control_log.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# CASE A : WARN 줄
warn = [l.strip() for l in lines if " WARN " in l]
print("A) WARN", len(warn), "줄")

# CASE B : 특정 유형 (지게차근접) - 시각과 구역만
forklift = [l for l in lines if "지게차근접" in l]
print("B) 지게차근접", len(forklift), "줄")
for l in forklift:
    print("  ", l.split()[1], l.split()[3])

# CASE C : D구역 (칸이 4개 이상인 줄만 보고 판단)
d_zone = []
for l in lines:
    p = l.split()
    if len(p) >= 4 and p[3] == "D구역":
        d_zone.append(l.strip())
print("C) D구역", len(d_zone), "줄")

# CASE D : 날짜로 시작하는 ERROR 줄 → "시각 구역"
err = [l for l in lines if l.startswith("2026") and " ERROR " in l]
for l in err:
    print("D) 장비 오류:", l.split()[1], l.split()[3])