# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 24시간 위반 건수를 시간대별로 잘라 합계와 피크를 구한다.
import numpy as np  # 시간별 건수를 배열로 자르고 합과 평균을 구하려고 가져온다

hourly = np.array([  # 0번 칸이 0시이고 23번 칸이 23시다
    0, 0, 0, 0, 0, 1, 2, 6, 9, 5, 3, 2,
    1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0,
])

total = hourly.sum()  # 하루 전체 위반 건수를 더한다
average = hourly.mean()  # 24시간 평균 건수를 구한다
peak_hour = hourly.argmax()  # 가장 많은 칸 번호가 곧 피크 시각이다
peak_count = hourly.max()  # 그 시각의 건수는 배열의 최댓값이다
print(f"합계 {total}건, 평균 {average:.2f}건, 피크 {peak_hour}시 {peak_count}건")  # 합계, 소수 둘째 자리 평균, 피크를 한 줄로 출력한다

work = hourly[8:18]  # 8시부터 17시까지는 끝 시각 다음인 18 앞에서 자른다
work_sum = work.sum()  # 업무시간 건수를 더한다
work_ratio = work_sum / total * 100  # 하루 합계 대비 백분율을 구한다
print(f"업무시간: {work} 합 {work_sum}건 ({work_ratio:.0f}%)")  # 구간 배열, 합, 비율을 출력한다

morning = hourly[8:12].sum()  # 8시부터 11시까지 더한다
afternoon = hourly[13:18].sum()  # 13시부터 17시까지 더한다. 12시는 양쪽에서 뺀다
if morning > afternoon:  # 오전 합이 더 크면 오전이라고 적는다
    print(f"오전 {morning}건 > 오후 {afternoon}건 → 오전이 더 많다")  # 오전 합, 오후 합, 더 많은 쪽을 출력한다
elif afternoon > morning:  # 오후 합이 더 크면 부등호를 반대로 적는다
    print(f"오전 {morning}건 < 오후 {afternoon}건 → 오후가 더 많다")  # 오후가 더 많은 경우를 출력한다
else:  # 같으면 어느 쪽도 더 많지 않다
    print(f"오전 {morning}건 = 오후 {afternoon}건 → 같다")  # 두 합이 같으면 같다고 출력한다

before_work = hourly[5:8]  # 5시, 6시, 7시는 출근 직전 세 시간이다
after_work = hourly[18:].sum()  # 18시부터 배열 끝까지가 퇴근 후다
print(f"출근 전: {before_work} / 퇴근 후 합: {after_work}")  # 출근 전 세 칸과 퇴근 후 합을 출력한다

last_four = hourly[-4:]  # 음수 인덱스로 뒤에서 네 시간, 20시부터 23시를 자른다
even_hours = hourly[::2]  # 두 칸마다 하나씩 건너뛰어 짝수 시각만 남긴다
flipped_head = hourly[::-1][:3]  # 23시부터 거꾸로 놓은 뒤 앞의 세 칸을 자른다
print(f"마지막 4시간: {last_four}")  # 20시부터 23시 네 칸을 출력한다
print(f"짝수 시각: {even_hours}")  # 0시부터 22시까지 짝수 시각만 출력한다
print(f"뒤집어 앞 3개: {flipped_head}")  # 뒤집으면 23시, 22시, 21시가 앞에 온다
