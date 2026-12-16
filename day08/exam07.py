# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import os
os.makedirs("notes", exist_ok=True)
PATH = "notes/check.txt"

# (1) 새 파일로 시작 (제목 한 줄)
with open(PATH, "w", encoding="utf-8") as f:
    f.write("작업 전 점검 메모\n")

# (2) 메모 3줄 이어 쓰기
memos = ["보호구 착용 확인", "비상구 통로 확보", "B구역 누유 발견"]
with open(PATH, "a", encoding="utf-8") as f:
    for m in memos:
        f.write(m + "\n")

# (3) 다시 읽어 번호 붙여 출력 (첫 줄은 제목)
with open(PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(lines[0].strip())
num = 1
for line in lines[1:]:
    print(f"  {num}. {line.strip()}")
    num += 1

# (4) "누유"가 들어간 줄만 찾기
for line in lines:
    if "누유" in line:
        print("확인 필요:", line.strip())