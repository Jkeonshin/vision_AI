# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

import numpy as np

# 주어진 데이터
names = ["김민준", "이서연", "박민수", "최지우", "정하늘"]
items = ["보호구", "작업절차", "위험인지", "비상대응"]
scores = np.array([[90, 85, 78, 88],
                   [72, 95, 80, 66],
                   [55, 70, 82, 75],
                   [88, 58, 91, 84],
                   [95, 92, 89, 97]])

# 여기에 코드를 작성하세요


park = scores[names.index("박민수")]  # 박민수 행을 통째로 꺼낸다
gear = scores[:, items.index("보호구")]  # 보호구는 첫 번째 열이다
means = scores.mean(axis=1)  # 각 사람의 네 과목 평균을 구한다
mean_text = " ".join(str(value) for value in means)  # 칸 맞춤 공백 없이 평균을 한 줄로 잇는다
best = names[scores.argmax() // scores.shape[1]]  # 편 번호를 열 개수로 나누면 최고점 사람 행이다
worst = names[scores.argmin() // scores.shape[1]]  # 같은 방식으로 최저점 사람 행을 구한다
low = [names[i] for i, row in enumerate(scores) if (row < 60).any()]  # 60점 미만 칸이 하나라도 있는 사람을 고른다


print(f"표 크기: {scores.shape}")  # 행은 사람 5명, 열은 과목 4개다
print(f"박민수: {park} 평균 {park.mean()}")  # 네 과목 점수와 그 평균을 출력한다
print(f"보호구 점수: {gear} 최저 {names[gear.argmin()]}")  # 열에서 가장 낮은 칸의 사람 이름을 출력한다
print(f"사람별 평균: [{mean_text}]")  # 김민준부터 정하늘까지 평균을 출력한다
print(f"최고: {best} / 최저: {worst}")  # 표 전체에서 가장 높은 칸과 낮은 칸의 이름을 출력한다
print(f"재교육 대상: {low}")  # 이름 리스트 형태로 재교육 대상을 출력한다
print("[관리자 보고]")  # 보고 문장 앞에 제목을 붙인다
print(f"60점 미만 항목이 있는 {len(low)}명({', '.join(low)})을 다음 주 재교육에 배정합니다.")  # 인원과 이름을 한 문장으로 출력한다    

#- 출력 예 -
# 표 크기: (5, 4)
# 박민수: [55 70 82 75] 평균 70.5
# 보호구 점수: [90 72 55 88 95]* 최저 박민수
# 사람별 평균: [85.25 78.25 70.5 80.25 93.25]
# 최고: 정하늘 / 최저: 박민수
# 재교육 대상: ['박민수', '최지우']
# [관리자 보고]
# 60점 미만 항목이 있는 2명(박민수, 최지우)을 다음 주 재교육에 배정합니다.