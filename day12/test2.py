# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# ■ 문제  어두운 야간 CCTV 일부를 밝기·대비·반전으로 보정하고, uint8 넘침 없이 처리했는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - astype(np.int64) / astype(np.uint8)
#   - 배열 + 숫자, 배열 * 숫자, 255 - 배열
#   - np.clip(배열, 0, 255)
#   - max, np.hstack, plt.imshow
#
# ■ 할 일
#   ① 계산용으로 int64로 바꾸기
#   ② 밝기 +100 → 0~255로 자르고 → uint8
#   ③ 대비 ×2.5 → 0~255로 자르고 → uint8
#   ④ 원본 반전
#   ⑤ 네 배열의 최댓값과 '값이 255인 칸 수' 출력
#   ⑥ uint8 그대로 +100 한 결과의 4번째 줄을 출력해 넘침 확인
#   ⑦ 원본과 대비 보정본을 가로로 붙여 그림으로 비교
#
# ■ 출력 예
#   원본    최대 125  255인 칸 0개
#   +100  최대 225  255인 칸 0개
#   ×2.5  최대 255  255인 칸 4개
#   반전    최대 225  255인 칸 0개
#   넘침 예: [131 136 141 139 220 225]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import matplotlib.pyplot as plt

# 주어진 데이터 : 야간 CCTV 일부 (작업자 머리와 조명 반사)
night = np.array([[30, 35, 40, 38, 32, 30],
                  [34, 80, 85, 40, 36, 31],
                  [36, 82, 90, 42, 35, 33],
                  [31, 36, 41, 39, 120, 125],
                  [30, 33, 37, 36, 118, 122]], dtype=np.uint8)

night_int = night.astype(np.int64)  # 계산 중 값이 255를 넘어도 넘치지 않도록 정수 범위를 넓힌다.
bright = np.clip(night_int + 100, 0, 255).astype(np.uint8)  # 밝기를 100 높이고 범위를 제한한 뒤 영상 자료형으로 바꾼다.
contrast = np.clip(night_int * 2.5, 0, 255).astype(np.uint8)  # 각 값을 2.5배 하고 255를 넘는 값은 255로 맞춘다.
inverted = (255 - night_int).astype(np.uint8)  # 원래 값을 255에서 빼서 밝고 어두운 부분을 뒤집는다.

for name, data in (("원본", night), ("+100", bright), ("×2.5", contrast), ("반전", inverted)):  # 네 배열을 차례로 확인한다.
    maximum = max(max(row) for row in data)  # 각 줄의 최댓값 중 가장 큰 값을 구한다.
    count = 0  # 값이 255인 칸을 세기 전에 개수를 0으로 둔다.
    for row in data:  # 배열에서 한 줄씩 꺼낸다.
        for value in row:  # 해당 줄의 값을 하나씩 확인한다.
            if value == 255:  # 현재 칸의 값이 255인지 판단한다.
                count += 1  # 255인 칸을 찾으면 개수를 하나 늘린다.
    print(f"{name:<4} 최대 {maximum}  255인 칸 {count}개")  # 배열 이름과 최댓값, 255인 칸 수를 출력한다.

unsafe_bright = night + 100  # uint8 그대로 계산한다. 이 데이터는 최대 225라 실제 넘침은 없다.
print("넘침 예:", unsafe_bright[3])  # 인덱스 3에 있는 네 번째 줄을 출력한다.

comparison = np.hstack((night, contrast))  # 왼쪽에 원본, 오른쪽에 대비 보정본을 붙인다.
plt.imshow(comparison, cmap="gray", vmin=0, vmax=255)  # 두 영상을 같은 밝기 기준의 흑백 그림으로 표시한다.
plt.savefig("night_contrast.png")
plt.show()  # 완성한 비교 그림을 화면에 보여 준다.
