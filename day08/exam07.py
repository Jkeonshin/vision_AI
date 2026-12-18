# 12월 9일 실습 ⑦ — 점검 메모를 저장하고 누유가 기록된 줄을 찾는다.
# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

os.makedirs("notes", exist_ok=True)  # notes 폴더가 이미 있으면 그대로 사용한다.
PATH = "notes/check.txt"

# (1) "w" 모드로 기존 내용을 비우고 제목 한 줄을 쓴다.
with open(PATH, "w", encoding="utf-8") as f:
    f.write("작업 전 점검 메모\n")  # \n으로 제목 다음에 줄을 바꾼다.

# (2) "a" 모드로 제목 뒤에 메모 세 줄을 이어 쓴다.
memos = ["보호구 착용 확인", "비상구 통로 확보", "B구역 누유 발견"]
with open(PATH, "a", encoding="utf-8") as f:
    for m in memos:
        f.write(m + "\n")  # write()는 자동으로 줄을 바꾸지 않는다.

# (3) "r" 모드로 파일을 읽고 제목을 제외한 메모에만 번호를 붙인다.
with open(PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()  # 한 줄이 리스트의 한 항목이 된다.

print(lines[0].strip())  # 첫 줄은 제목이므로 번호 없이 출력한다.
num = 1
for line in lines[1:]:  # 두 번째 줄부터 마지막 줄까지 반복한다.
    print(f"  {num}. {line.strip()}")  # 줄 끝의 개행 문자를 제거한다.
    num += 1  # 다음 메모의 번호를 1씩 늘린다.

# (4) "누유"가 들어간 줄만 찾아 별도로 출력한다.
for line in lines:
    if "누유" in line:  # 문자열에 해당 단어가 포함되어 있는지 확인한다.
        print("확인 필요:", line.strip())
