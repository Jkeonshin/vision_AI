# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 요일 가중치와 구역 위험도를 위반표 전체에 한 번에 곱해 위험 점수를 만든다.
import numpy as np  # 표와 한 줄을 자리만 맞춰 곱하려고 가져온다

zones = ["A구역", "B구역", "C구역", "D구역"]  # 행 번호로 구역 이름을 찾는다
week = np.array([[3, 1, 4, 2, 0, 1, 0],  # A구역 월~일 위반 건수다
                 [2, 2, 1, 5, 3, 0, 0],  # B구역이다
                 [0, 1, 0, 1, 2, 4, 3],  # C구역이다
                 [1, 0, 2, 1, 1, 0, 1]])  # D구역이다
day_w = np.array([1, 1, 1, 1, 1, 2, 2])  # 토·일만 2배인 요일 가중치 (7,)다
zone_risk = np.array([3, 2, 1, 1])  # A부터 D까지 구역 위험도 (4,)다

weighted = week * day_w  # (4, 7)에 (7,)를 곱하면 같은 요일이 네 구역에 같이 곱해진다
print(weighted, weighted.shape)  # 주말만 두 배가 된 표와 크기를 확인한다

risk_col = zone_risk.reshape(len(zones), 1)  # (4,)를 (4, 1)로 세워 행마다 다른 배수가 되게 한다
print(f"구역 위험도 shape: {risk_col.shape}")  # 세로 한 줄로 바뀌었는지 본다

score = weighted * risk_col  # 요일 가중치가 이미 들어간 표에 구역 위험도를 한 번에 곱한다
print(score)  # 칸마다 위반 건수 × 요일 가중치 × 구역 위험도인 점수표다

zone_score = score.sum(axis=1)  # 가로로 더하면 구역별 위험 점수 합이 된다
top = zone_score.argmax()  # 합이 가장 큰 행 번호다
print(f"위험 점수: {zone_score} → 최고 {zones[top]}")  # 번호로 가장 위험한 구역 이름을 붙인다

try:
    week * zone_risk  # (4,)는 열 7개에 안 맞아서 그대로는 곱할 수 없다
except ValueError as error:  # 모양이 안 맞으면 NumPy가 ValueError를 낸다
    print(f"ValueError: {error}")  # 에러 종류와 원문을 그대로 출력한다
