# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 탐지 8건을 신뢰도와 종류로 걸러 재확인 번호와 표시용 라벨을 만든다.
import numpy as np  # 조건으로 True/False 배열을 만들고 그 칸만 골라 쓰려고 가져온다

labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람"])  # 탐지된 종류 8건이다
scores = np.array([0.91, 0.42, 0.88, 0.67, 0.35, 0.55, 0.49, 0.97])  # 같은 순서의 신뢰도다

mask = scores >= 0.5  # 0.5 이상만 믿을 탐지로 표시한다
count = mask.sum()  # True 개수가 믿을 탐지 건수다
ratio = mask.mean() * 100  # True 비율을 퍼센트로 바꾼다
print(f"믿을 탐지: {count} 건 ({ratio:.0f}%)")  # 건수와 비율을 한 줄로 출력한다

print(labels[mask], scores[mask])  # 믿을 칸의 종류와 신뢰도만 꺼낸다

worker = (labels == "사람") & (scores >= 0.5)  # 사람이면서 신뢰도도 기준 이상인 칸이다
print(f"작업자: {worker.sum()} 명")  # 그 칸의 개수가 작업자 수다

numbers = np.arange(len(scores))  # 0번부터 탐지 순서 번호다
check = (scores >= 0.4) & (scores < 0.6)  # 0.4 이상 0.6 미만은 재확인 대상이다
print("재확인 대상 번호:", numbers[check])  # 애매한 칸의 번호만 출력한다

exclude = (labels != "사람") | (scores < 0.5)  # 사람이 아니거나 신뢰도가 낮으면 제외한다
print("제외 번호:", numbers[exclude])  # 제외 조건에 걸린 번호를 출력한다

display = np.where(mask, labels, "무시")  # 믿을 탐지는 종류를 두고 나머지는 무시로 바꾼다
print(display)  # 화면에 붙일 라벨 배열을 출력한다
