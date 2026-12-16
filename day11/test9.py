# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 구역별 요일 위반표에서 주중과 주말을 잘라 합계와 최다 구역을 보고한다.
import numpy as np  # 구역과 요일로 된 표를 잘라 합과 최다 구역을 구하려고 가져온다

zones = ["A구역", "B구역", "C구역", "D구역"]  # 행 순서가 구역 이름이다
days = ["월", "화", "수", "목", "금", "토", "일"]  # 열 순서가 월부터 일까지다
week = np.array([  # 앞 5열은 주중, 뒤 2열은 주말 위반 건수다
    [3, 1, 4, 2, 0, 1, 0],
    [2, 2, 1, 5, 3, 0, 1],
    [0, 1, 0, 1, 2, 4, 3],
    [1, 0, 2, 4, 1, 0, 0],
])

print(f"표 크기: {week.shape}")  # 구역 4행, 요일 7열인지 출력한다
print(f"주간 합계: {week.sum()}")  # 표 전체 위반 건수를 더한다

b_row = zones.index("B구역")  # B구역이 몇 번째 행인지 찾는다
b_week = week[b_row]  # B구역 한 주 전체를 한 행으로 꺼낸다
print(f"B구역 한 주: {b_week} 합 {b_week.sum()}")  # B구역 요일별 건수와 그 합을 출력한다

wed_col = days.index("수")  # 수요일이 몇 번째 열인지 찾는다
print(f"수요일 전 구역: {week[:, wed_col]}")  # 수요일 열을 구역 순서대로 출력한다

fri_col = days.index("금")  # 금요일은 주중의 마지막 열이다
sat_col = days.index("토")  # 토요일은 주말의 첫 열이다
weekday = week[:, :fri_col + 1]  # 월부터 금까지는 끝 다음 칸 앞에서 자른다
weekend = week[:, sat_col:]  # 토부터 끝까지가 주말이다
print(f"주중(월~금): {weekday.shape} 합 {weekday.sum()}")  # 주중 부분 표의 크기와 합을 출력한다
print(f"주말 합: {weekend.sum()}")  # 토, 일 두 열의 합을 출력한다

zone_totals = []  # 구역마다 한 주 합을 같은 순서로 담는다
for row in week:  # 표를 위쪽 구역부터 한 행씩 본다
    zone_totals.append(int(row.sum()))  # 그 구역의 7일 합을 정수로 넣는다
zone_totals = np.array(zone_totals)  # 가장 많은 구역 번호를 구하려고 배열로 만든다
top = zone_totals.argmax()  # 합이 가장 큰 행 번호다
total_text = " ".join(str(value) for value in zone_totals)  # 칸 맞춤 공백 없이 구역 합계를 잇는다
print(f"구역별 합계: [{total_text}]")  # A구역부터 D구역까지 합계를 출력한다
print(f"가장 많은 구역: {zones[top]}")  # 그 행 번호로 구역 이름을 출력한다

c_row = zones.index("C구역")  # C구역이 몇 번째 행인지 찾는다
c_weekend = week[c_row, sat_col:].sum()  # C구역의 토, 일 건수를 더한다
c_weekday = week[c_row, :fri_col + 1].sum()  # C구역의 월~금 건수를 더한다
print(f"C구역 주말: {c_weekend} / 주중: {c_weekday}")  # 주말과 주중 건수를 나란히 출력한다

print("[관리자 보고]")  # 보고 문장 앞에 제목을 붙인다
print(f"최다 구역은 {zones[top]}이며 한 주 {zone_totals[top]}건입니다.")  # 합이 가장 큰 구역과 건수를 적는다
print(f"C구역은 주말 {c_weekend}건이 주중 {c_weekday}건보다 많습니다. 주말 순찰을 늘려야 합니다.")  # 주말이 더 많은 C구역의 조치를 적는다

# 출력 예
# 표 크기: (4, 7)
# 주간 합계: 44
# B구역 한 주: [2 2 1 5 3 0 1] 합 14
# 수요일 전 구역: [4 1 0 2]
# 주중(월~금): (4, 5) 합 35
# 주말 합: 9
# 구역별 합계: [11 14 11 8]
# 가장 많은 구역: B구역
# C구역 주말: 7 / 주중: 4
# [관리자 보고]
# 최다 구역은 B구역이며 한 주 14건입니다.
# C구역은 주말 7건이 주중 4건보다 많습니다. 주말 순찰을 늘려야 합니다.
