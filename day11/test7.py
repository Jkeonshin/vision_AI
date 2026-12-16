# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 하루 24시간 위반 건수를 구간별로 잘라 관리자 보고 문장으로 바꾼다.
import numpy as np  # 시간별 건수를 배열로 잘라 합과 피크를 구하려고 가져온다

hourly = np.array([  # 0번 칸이 0시이고 23번 칸이 23시다
    0, 0, 0, 0, 1, 1, 3, 7, 11, 6, 4, 3,  # 0시부터 11시까지 위반 건수다
    1, 5, 6, 4, 3, 2, 2, 1, 0, 0, 0, 0,  # 12시부터 23시까지 위반 건수다
])

total = hourly.sum()  # 하루 전체 위반 건수를 더한다
print(f"하루 위반: {total} 건")  # 하루 합계를 출력한다

work = hourly[8:18]  # 8시부터 17시까지는 끝 시각 다음인 18 앞에서 자른다
work_sum = work.sum()  # 업무시간 건수를 더한다
work_ratio = work_sum / total * 100  # 하루 합계 대비 백분율을 구한다
print(f"업무시간(8~17시): {work_sum}건 ({work_ratio:.0f}%)")  # 업무시간 합과 비율을 출력한다

peak = hourly.argmax()  # 가장 많은 칸 번호가 곧 피크 시각이다
print(f"피크: {peak} 시 {hourly[peak]} 건")  # 피크 시각과 그 시각의 건수를 출력한다

around = hourly[peak - 1:peak + 2]  # 피크 앞 1시간과 뒤 1시간을 포함한 세 칸을 자른다
around_sum = around.sum()  # 피크 앞뒤 세 시간의 건수를 더한다
start = peak - 1  # 세 시간 구간의 시작 시각이다
end = peak + 1  # 세 시간 구간의 끝 시각이다
print(f"피크 앞뒤 3시간({start}~{end}시): {around} 합 {around_sum}건")  # 구간 배열과 합을 출력한다

after = hourly[18:].sum()  # 18시부터 배열 끝까지의 건수를 더한다
print(f"18시 이후: {after} 건")  # 퇴근 이후 합계를 출력한다

around_ratio = around_sum / total * 100  # 피크 세 시간이 하루에서 차지하는 백분율을 구한다
print("[관리자 보고]")  # 보고 문장 앞에 제목을 붙인다
print(f"  위반의 {around_ratio:.0f}%가 {start}~{end}시에 몰립니다. 출근 시간대 입구 PPE 점검을 강화해야 합니다.")  # 비율과 출근 시간 조치 문장을 출력한다
