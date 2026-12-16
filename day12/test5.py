# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import numpy as np  # 넘파이 라이브러리를 np라는 이름으로 불러오기

# AI 탐지 결과 8건
labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람"])  # 탐지된 종류 저장
scores = np.array([0.91, 0.42, 0.88, 0.67, 0.35, 0.55, 0.49, 0.97])  # 각 탐지의 신뢰도 저장

# ① 신뢰도 0.5 이상인 탐지의 개수와 비율
mask = scores >= 0.5  # 신뢰도가 0.5 이상이면 True로 저장
count = mask.sum()  # True의 개수 구하기
ratio = mask.mean() * 100  # 평균을 구하고 100을 곱해서 백분율로 변환
print(f"믿을 탐지: {count} 건 ({ratio:.0f}%)")  # 개수와 비율 출력

# ② 믿을 탐지의 종류와 신뢰도
print(labels[mask], scores[mask])  # 조건에 맞는 종류와 신뢰도만 출력

# ③ 신뢰도 0.5 이상인 사람의 수
worker = (labels == "사람") & (scores >= 0.5)  # 사람이면서 신뢰도가 0.5 이상인 대상 찾기
print("작업자:", worker.sum(), "명")  # 조건에 맞는 작업자 수 출력

# ④ 신뢰도 0.4 이상 0.6 미만인 재확인 대상
numbers = np.arange(8)  # 0부터 7까지 번호 만들기
check = (scores >= 0.4) & (scores < 0.6)  # 두 조건을 모두 만족하는 대상 찾기
print("재확인 대상 번호:", numbers[check])  # 재확인할 대상의 번호 출력

# ⑤ 사람이 아니거나 신뢰도가 0.5 미만인 대상
exclude = (labels != "사람") | (scores < 0.5)  # 두 조건 중 하나라도 해당하는 대상 찾기
print("제외 번호:", numbers[exclude])  # 제외할 대상의 번호 출력

# ⑥ 표시용 배열 만들기
display = np.where(mask, labels, "무시")  # 신뢰도가 0.5 이상이면 종류를 유지하고 미만이면 무시로 변경
print(display)  # 최종 표시용 배열 출력