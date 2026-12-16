# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 구역별 요일 위반표에서 칸, 행, 열, 부분 표를 꺼내고 기록 하나를 고친다.
import numpy as np  # 구역과 요일로 된 표를 만들고 행과 열을 꺼내려고 가져온다

zones = ["A구역", "B구역", "C구역", "D구역"]  # 행 순서가 구역 이름이다
days = ["월", "화", "수", "목", "금"]  # 열 순서가 요일이다
week = np.array([  # 행은 구역, 열은 월~금 위반 건수다
    [3, 1, 4, 2, 0],
    [2, 2, 1, 5, 3],
    [0, 1, 0, 1, 2],
    [1, 0, 2, 4, 1],
])

b_row = zones.index("B구역")  # B구역이 몇 번째 행인지 찾는다
thu_col = days.index("목")  # 목요일이 몇 번째 열인지 찾는다
print(f"표 크기: {week.shape}")  # 행 4, 열 5인 표인지 출력한다
print(f"B구역 목요일: {week[b_row, thu_col]}")  # B구역 행과 목요일 열이 만나는 칸을 출력한다

c_row = zones.index("C구역")  # C구역이 몇 번째 행인지 찾는다
c_week = week[c_row]  # C구역 한 주 전체를 한 행으로 꺼낸다
fri_col = days.index("금")  # 금요일이 몇 번째 열인지 찾는다
print(f"C구역 한 주: {c_week} 합 {c_week.sum()}")  # C구역 요일별 건수와 그 합을 출력한다
print(f"금요일 전 구역: {week[:, fri_col]}")  # 금요일 열을 구역 순서대로 출력한다

a_row = zones.index("A구역")  # A구역 행 번호다. 부분 표의 시작 행이다
mon_col = days.index("월")  # 월요일 열 번호다. 부분 표의 시작 열이다
wed_col = days.index("수")  # 수요일 열 번호다. 끝은 빠지므로 다음 칸까지 자른다
part = week[a_row:b_row + 1, mon_col:wed_col + 1]  # A·B구역의 월~수 부분 표를 꺼낸다
print(f"A·B 월~수:\n{part} {part.shape}")  # 부분 표와 그 크기를 출력한다

thursday = week[:, thu_col]  # 목요일 열만 모아 구역별 건수를 본다
top_row = thursday.argmax()  # 가장 많은 칸의 행 번호를 구한다
print(f"목요일 최다: {zones[top_row]} {thursday.max()} 건")  # 그 행 번호로 구역 이름과 건수를 출력한다

d_row = zones.index("D구역")  # D구역이 몇 번째 행인지 찾는다
tue_col = days.index("화")  # 화요일이 몇 번째 열인지 찾는다
week[d_row, tue_col] = 2  # D구역 화요일 기록을 0에서 2로 고친다
print(f"수정 후 D구역: {week[d_row]}")  # 고친 뒤 D구역 한 주를 다시 출력한다
