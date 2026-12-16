# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 4구역 x 7일 위반표를 axis로 행·열 집계하고, 6x8 화면에서 밝은 방향을 찾는다.
import numpy as np  # 표를 한 번에 행·열로 더하고 평균·표준편차·위치를 구하려고 가져온다

zones = ["A구역", "B구역", "C구역", "D구역"]  # 행 번호 0부터가 구역 이름이다
days = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]  # 열 번호로 요일 이름을 찾는다
week = np.array([  # 행은 구역, 열은 월~일 위반 건수다. 합은 A11 B13 C11 D8이다
    [3, 1, 4, 2, 0, 1, 0],
    [2, 2, 1, 5, 3, 0, 0],
    [0, 1, 0, 1, 2, 4, 3],
    [1, 0, 2, 4, 1, 0, 0],
])

zone_sum = week.sum(axis=1)  # axis=1은 가로로 더해 구역마다 7일 합계가 된다
day_sum = week.sum(axis=0)  # axis=0은 세로로 더해 요일마다 4구역 합계가 된다
print(f"구역별 {zone_sum} {zone_sum.shape}")  # 합계와 행 개수 (4,)를 확인한다
print(f"요일별 {day_sum} {day_sum.shape}")  # 합계와 열 개수 (7,)를 확인한다

zone_max = week.max(axis=1)  # 구역마다 가장 많이 걸린 하루 건수다
day_mean = np.round(week.mean(axis=0), 1)  # 요일마다 구역 평균을 소수 첫째 자리로 맞춘다
print(f"구역별 하루 최대 {zone_max}")  # 그 구역에서 가장 붐빈 하루를 본다
print(f"요일별 평균 {day_mean}")  # 그 요일의 구역 평균 건수를 본다

top_day = day_sum.argmax()  # 합이 가장 큰 열 번호다
top_zone = zone_sum.argmax()  # 합이 가장 큰 행 번호다
print(f"최다 {days[top_day]}•{zones[top_zone]}")  # 번호로 요일 이름과 구역 이름을 꺼낸다

zone_std = np.round(week.std(axis=1), 1)  # 구역마다 요일 간 들쭉날쭉 정도를 소수 첫째 자리로 본다
bumpy = zone_std.argmax()  # 표준편차가 가장 큰 행이 가장 들쭉날쭉한 구역이다
print(f"구역별 표준편차 {zone_std}")  # 네 구역의 표준편차를 나란히 본다
print(f"들쭉날쭉 {zones[bumpy]}")  # 그 행 번호로 구역 이름을 출력한다

screen = np.array([  # 6행 8열 화면. 4행을 가장 밝게 두고 3열에 세로 밝은 줄을 넣는다
    [20, 20, 20, 40, 20, 20, 20, 20],
    [40, 40, 40, 60, 40, 40, 40, 40],
    [60, 60, 60, 80, 60, 60, 60, 60],
    [80, 80, 80, 100, 80, 80, 80, 80],
    [120, 130, 140, 200, 150, 140, 130, 120],
    [70, 70, 70, 100, 70, 70, 70, 70],
])
row_mean = screen.mean(axis=1)  # 한 행의 가로 평균이 그 행의 밝기다
col_mean = screen.mean(axis=0)  # 한 열의 세로 평균이 그 열의 밝기다
bright_row = row_mean.argmax()  # 평균이 가장 큰 행 번호다
bright_col = col_mean.argmax()  # 평균이 가장 큰 열 번호다
print(f"행별 평균 밝기 {np.round(row_mean, 1)}")  # 어느 행이 밝은지 숫자를 본다
print(f"열별 평균 밝기 {np.round(col_mean, 1)}")  # 어느 열이 밝은지 숫자를 본다
print(f"가장 밝은 행 {bright_row}")  # 확인 예는 4행이다
print(f"가장 밝은 열 {bright_col}")  # 세로로 밝은 줄의 열 번호다
