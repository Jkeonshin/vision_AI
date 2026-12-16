# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 슬라이스로 고친 값이 원본에 닿는지 보고, 원본을 지키는 복사 방법을 확인한다.
import numpy as np  # 시간별 건수를 배열로 만들고 잘라 고치려고 가져온다


def make_hourly():
    return np.array([2, 1, 3, 0, 1, 1, 2, 6, 9, 5, 3, 2,  # 0시부터 11시까지. 앞쪽 야간에 센서 오류가 섞여 있다
                     1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])  # 12시부터 23시까지다


hourly = make_hourly()  # 첫 실험용 원본을 만든다
rush = hourly[7:10]  # 7시부터 9시까지는 복사 없이 잘라 원본과 같은 칸을 본다
rush[0] = 0  # 자른 배열의 첫 칸인 7시를 0으로 고친다
print(f"view 실험 → 원본 7시: {hourly[7]}")  # 복사 없이 고치면 원본 7시도 0이 된다

hourly = make_hourly()  # 망가진 원본을 버리고 기록을 다시 만든다
rush = hourly[7:10].copy()  # 7시부터 9시를 떼어 내 원본과 따로 둔다
rush[0] = 0  # 복사본의 7시만 0으로 고친다
print(f"copy 실험 → 원본 7시: {hourly[7]}")  # 복사본만 고쳤으므로 원본 7시는 6으로 남는다

report = hourly.copy()  # 보고용은 원본 전체를 복사해 원본 기록을 지킨다
report[0:6] = 0  # 보고용에서 0시부터 5시까지 센서 오류를 0으로 지운다
print(f"원본 0~5시: {hourly[0:6]} 합계 {sum(hourly)}")  # 원본의 야간 구간과 하루 합계를 출력한다
print(f"보고 0~5시: {report[0:6]} 합계 {sum(report)}")  # 야간을 지운 보고용 구간과 합계를 나란히 출력한다
