# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# (1) 문자열 → 정수, 실패하면 None
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_int("85"), to_int("8 5"), to_int(""))

# (2) 평균 : 빈 리스트면 0
def safe_average(scores):
    try:
        return sum(scores) / len(scores)
    except ZeroDivisionError:
        return 0

print(safe_average([70, 80]), safe_average([]))

# (3) 작업자 조회 : 없는 ID면 "미등록"
workers = {"W001": "김안전", "W002": "이작업"}
def find_worker(wid):
    try:
        return workers[wid]
    except KeyError:
        return "미등록"

print(find_worker("W001"), find_worker("W009"))

# (4) 여러 값 변환 : 성공·실패 개수
raw = ["85", "abc", "42", "", "91"]
ok, fail = 0, 0
for r in raw:
    try:
        int(r)
        ok += 1
    except ValueError:
        fail += 1
print(f"성공 {ok}건, 실패 {fail}건")