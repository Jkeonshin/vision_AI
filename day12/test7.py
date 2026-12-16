# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import numpy as np  # 배열 계산을 위한 NumPy 라이브러리를 np라는 이름으로 불러옵니다.

noise = np.array([  # 하루 동안 시간별로 측정한 소음값을 NumPy 배열로 만듭니다.
    62, 60, 58, 61, 63, 70, 78, 84, 88, 86, 83, 79,     # 0~11시의 소음값을 순서대로 저장합니다. (단위: dB)
    76, 82, 87, 89, 85, 80, 72, 68, 65, 63, 62, 61,     # 12~23시의 소음값을 순서대로 저장합니다. (단위: dB)
])                                                      # 시간별 소음값 24개를 담은 배열 생성을 마칩니다.
hours = np.arange(24)  # 소음값에 대응하는 시각인 0부터 23까지의 정수 배열을 만듭니다.

# ① 센서값을 2dB 보정하고 평균, 최대값, 최대 소음 시각 구하기
fixed = noise + 2                                                                 # 모든 소음값에 2dB를 더해 센서 측정값을 보정합니다.
max_hour = hours[fixed.argmax()]                                                  # 최대 소음값이 처음 나타나는 위치를 찾아 해당 시각을 저장합니다.
print(f"보정 후 평균: {fixed.mean():.1f} dB / 최대: {fixed.max()} dB {max_hour} 시")  # 평균은 소수점 한 자리로, 최대 소음값과 발생 시각은 함께 출력합니다.

# ② 85dB 이상인 위험 시간 수와 시각 목록 구하기
danger_mask = fixed >= 85  # 보정 소음이 85dB 이상인 위치는 True, 나머지는 False인 배열을 만듭니다.
danger_hours = hours[danger_mask]  # True인 위치의 시각만 골라 위험 시각 배열로 저장합니다.
print(f"85dB 이상: {danger_mask.sum()} 시간 + {danger_hours} 시")  # True를 1로 합산해 위험 시간 수를 구하고 해당 시각 목록과 함께 출력합니다.

# ③ 80dB 이상, 85dB 미만인 주의 시각 구하기
caution_mask = (fixed >= 80) & (fixed < 85)  # 두 조건을 원소별 AND(&)로 연결해 80dB 이상 85dB 미만인 위치를 찾습니다.
print(f"주의(80~84): {hours[caution_mask]} 시")  # 주의 조건이 True인 시각만 골라 출력합니다.

# ④ 업무시간은 8~17시를 모두 포함 (슬라이싱의 끝인 18은 제외)
work = fixed[8:18]  # 인덱스 8부터 17까지, 즉 8~17시의 보정 소음값 10개를 추출합니다.
work_ratio = (work >= 85).mean() * 100  # 위험 여부의 평균(True=1, False=0)에 100을 곱해 업무시간 중 위험 비율을 구합니다.
print(f"업무시간 85dB 이상 비율: {work_ratio:.0f}%")  # 위험 비율을 소수점 없이 반올림하여 백분율로 출력합니다.

# ⑤ 모든 시각의 상태 배열을 만들고 12~17시만 출력하기
status = np.where(danger_mask, "위험", np.where(caution_mask, "주의", "정상"))  # 위험 조건이면 '위험', 그 외에는 주의 조건에 따라 '주의' 또는 '정상'을 지정합니다.
print(f"12~17시: {status[12:18]}")  # 상태 배열에서 12~17시에 해당하는 항목 6개를 출력합니다.

# ⑥ 위험 시간 수, 업무시간 비율, 처음과 마지막 위험 시각으로 보고하기
print("[관리자 보고]")  # 관리자 보고의 제목을 출력합니다.
print(f"85dB 이상이 하루 {danger_hours.size}시간, 업무시간의 {work_ratio:.0f}%입니다.")  # 위험 시각의 개수와 업무시간 중 위험 비율을 문장으로 출력합니다.
if danger_hours.size > 0:  # 위험 시각이 하나 이상 있는지 확인합니다.
    print(f"{danger_hours[0]}~{danger_hours[-1]}시 작업자는 귀마개 착용을 점검해야 합니다.")  # 첫 위험 시각([0])과 마지막 위험 시각([-1])을 이용해 점검 안내를 출력합니다.
else:  # 위험 시각이 하나도 없을 때 실행할 부분입니다.
    print("85dB 이상인 시각이 없습니다. 정기적인 소음 점검을 유지하세요.")  # 위험 소음이 없음을 알리고 정기 점검을 안내합니다.
