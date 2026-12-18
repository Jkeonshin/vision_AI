# 12월 9일 실습 ⑧ — 한글 파일의 인코딩 변환과 예외 처리
# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

os.makedirs("notes", exist_ok=True)  # notes 폴더가 없으면 만든다.

# (1) 한글 한 줄을 CP949로 저장한다.
with open("notes/cp949_memo.txt", "w", encoding="cp949") as f:
    f.write("A구역 헬멧 미착용\n")  # \n은 줄바꿈이다.

# (2) CP949로 저장한 파일을 UTF-8로 읽어 본다.
try:
    with open("notes/cp949_memo.txt", "r", encoding="utf-8") as f:
        print(f.read())  # 이 예제에서는 읽는 순간 오류가 발생한다.
except UnicodeDecodeError:  # 파일의 바이트를 UTF-8 문자로 해석할 수 없는 경우
    print("utf-8로는 못 읽음 → 저장한 약속표(cp949)와 다르다")

# (3) 원래 인코딩으로 읽고 UTF-8로 새 파일에 저장한다.
with open("notes/cp949_memo.txt", "r", encoding="cp949") as f:
    text = f.read()  # 파일 전체를 문자열로 읽는다.

with open("notes/utf8_memo.txt", "w", encoding="utf-8") as f:
    f.write(text)  # 원본의 줄바꿈까지 그대로 저장한다.

print("utf-8로 변환 저장:", text.strip())  # 출력할 때만 양끝 공백과 줄바꿈을 제거한다.


# (4) 파일이 있으면 줄 목록을, 없으면 빈 리스트를 반환한다.
def read_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()  # 한 줄이 리스트의 한 항목이 된다.
    except FileNotFoundError:  # 지정한 파일이 없을 때만 처리한다.
        return []


# 변환한 파일과 존재하지 않는 파일의 줄 수를 비교한다.
print(len(read_lines("notes/utf8_memo.txt")), len(read_lines("notes/none.txt")))
