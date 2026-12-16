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


# ■ 문제  지난주와 이번 주 구역별 위반 건수를 원소별 연산으로 비교해 증감·합계·증감률을 구한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - 배열 + - * / 배열, 배열 연산 숫자
#   - sum / argmax / argmin
#   - round, for문, f-string
#
# ■ 할 일
#   ① 구역별 증감(이번 주 - 지난주)과 2주 합계
#   ② 구역별 증감률(%) : 증감 / 지난주 × 100, 소수 첫째 자리
#   ③ 가장 많이 늘어난 구역, 가장 많이 줄어든 구역 이름
#   ④ 위반 1건당 벌점 5점 → 이번 주 구역별 벌점과 총 벌점
#   ⑤ for문으로 구역마다 '증가 / 감소 / 같음' 한 줄씩 출력
#
# ■ 출력 예
#   증감: [-3  2 -6  0  3] / 2주 합계: [13 12 14  8 15]
#   증감률(%): [-37.5  40.  -60.    0.   50. ]
#   최대 증가: E구역 / 최대 감소: C구역
#   벌점: [25 35 20 20 45] 총 145 점
#   A구역: 8 → 5 (감소)
#   B구역: 5 → 7 (증가)
#   C구역: 10 → 4 (감소)
#   D구역: 4 → 4 (같음)
#   E구역: 6 → 9 (증가)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역", "E구역"]
last = np.array([8, 5, 10, 4, 6])     # 지난주 위반 건수
this = np.array([5, 7, 4, 4, 9])      # 이번 주

change = this - last  # 이번 주 건수에서 지난주 건수를 빼서 구역별 증감을 구한다.
total = last + this  # 같은 구역의 지난주와 이번 주 건수를 더한다.
rate = np.round(change / last * 100, 1)  # 지난주 대비 증감률을 계산하고 소수 첫째 자리까지 반올림한다.
max_zone = zones[change.argmax()]  # 증감이 가장 큰 원소의 위치로 최대 증가 구역을 찾는다.
min_zone = zones[change.argmin()]  # 증감이 가장 작은 원소의 위치로 최대 감소 구역을 찾는다.
penalty = this * 5  # 이번 주 위반 건수에 건당 벌점 5점을 곱한다.
total_penalty = penalty.sum()  # 모든 구역의 이번 주 벌점을 더한다.

print(f"증감: {change} / 2주 합계: {total}")  # 구역별 증감과 2주 합계를 출력한다.
print(f"증감률(%): {rate}")  # 반올림한 구역별 증감률을 출력한다.
print(f"최대 증가: {max_zone} / 최대 감소: {min_zone}")  # 최대 증가와 최대 감소 구역 이름을 출력한다.
print(f"벌점: {penalty} 총 {total_penalty} 점")  # 구역별 벌점과 총 벌점을 출력한다.

for i in range(5):  # 다섯 구역의 위치를 하나씩 순서대로 확인한다.
    if change[i] > 0:  # 이번 주 건수가 지난주보다 늘었는지 확인한다.
        status = "증가"  # 건수가 늘어난 구역의 상태를 정한다.
    elif change[i] < 0:  # 이번 주 건수가 지난주보다 줄었는지 확인한다.
        status = "감소"  # 건수가 줄어든 구역의 상태를 정한다.
    else:  # 증감이 0인 경우를 처리한다.
        status = "같음"  # 두 주의 건수가 같은 구역의 상태를 정한다.
    print(f"{zones[i]}: {last[i]} → {this[i]} ({status})")  # 구역 이름과 두 주의 건수 및 상태를 한 줄로 출력한다.
