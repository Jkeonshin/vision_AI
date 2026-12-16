# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 빈 캔버스에 테두리와 X를 그려 출입금지 표지를 만들고, 반전·축소본과 함께 저장한다.
import numpy as np  # 0과 255로 된 표지 배열을 만들려고 가져온다
import matplotlib.pyplot as plt  # 배열을 흑백 PNG로 저장하려고 가져온다

sign = np.zeros((40, 40), dtype=np.uint8)  # 세로 40, 가로 40을 전부 0인 검정 캔버스로 만든다
sign[0:3, :] = 255  # 위쪽 세 줄을 흰색 테두리로 칠한다
sign[-3:, :] = 255  # 아래쪽 세 줄을 흰색 테두리로 칠한다
sign[:, 0:3] = 255  # 왼쪽 세 줄을 흰색 테두리로 칠한다
sign[:, -3:] = 255  # 오른쪽 세 줄을 흰색 테두리로 칠한다

for row in range(sign.shape[0]):  # 대각선을 맨 위 행부터 한 줄씩 긋는다
    sign[row:row + 2, row] = 255  # 왼위→오른아래 대각선을 아래로 두 칸 두께로 칠한다
    sign[row:row + 2, sign.shape[0] - 1 - row] = 255  # 오른위→왼아래 대각선도 같은 두께로 칠한다

flipped = sign[:, ::-1]  # 좌우를 뒤집어도 흰 칸 수는 그대로인지 보려고 복사 방향을 바꾼다
small = sign[::2, ::2]  # 행과 열을 한 칸씩 건너뛰어 20x20으로 줄인다
print(f"원본 {sign.shape} 흰 칸 {(sign // 255).sum()}")  # 원본 크기와 255인 칸 수를 출력한다
print(f"좌우반전 {flipped.shape} 흰 칸 {(flipped // 255).sum()}")  # 뒤집은 표지의 크기와 흰 칸 수를 출력한다
print(f"축소 {small.shape} 흰 칸 {(small // 255).sum()}")  # 축소본의 크기와 흰 칸 수를 출력한다

plt.imsave("sign.png", sign, cmap="gray", vmin=0, vmax=255)  # 0은 검정, 255는 흰색으로 원본을 저장한다
plt.imsave("sign_small.png", small, cmap="gray", vmin=0, vmax=255)  # 같은 밝기로 축소본을 저장한다
