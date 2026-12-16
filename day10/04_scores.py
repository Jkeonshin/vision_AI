# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 원본 점수표가 없어 교재의 판정 조건을 검사할 예시를 구성했다.
scores = [("김안전","75"), ("이작업","100"), ("박관리","9"),
          ("최현장","70"), ("한신입","88"), ("정안전","69")]
print("문자열 비교", "9" >= "70", "정수 비교", 9 >= 70)
# 읽을 때 숫자로 변환하면 100도 빠지지 않고 9도 섞이지 않는다.
passed = []
for name, text in scores:
    score = int(text)
    print(name, score, type(score))
    if score >= 70:
        passed.append(name)
print("70점 이상", passed)
assert passed == ["김안전","이작업","최현장","한신입"]
