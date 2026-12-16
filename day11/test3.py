# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 생성 함수로 이미지 크기 배열 4장을 만들고, 그림으로 본 뒤 PNG로 저장한다.
import numpy as np  # 정해진 크기와 값으로 배열을 만들려고 가져온다
import matplotlib.pyplot as plt  # 배열을 그림으로 보고 PNG로 남기려고 가져온다

black = np.zeros((60, 80), dtype=np.uint8)  # 세로 60, 가로 80을 전부 0인 검정 캔버스로 만든다
gray = np.full((60, 80), 128, dtype=np.uint8)  # 같은 크기를 모두 128인 회색으로 채운다
steps = np.arange(0, 256, 32).reshape(2, 4).astype(np.uint8)  # 0부터 32씩 8칸을 2행 4열 밝기 계단으로 만든다
np.random.seed(42)  # 가짜 바닥 숫자가 실행할 때마다 같게 나오게 씨앗을 고정한다
cctv = np.random.randint(80, 121, size=(60, 80)).astype(np.uint8)  # 80 이상 121 미만 정수를 세로 60, 가로 80으로 뽑는다

canvases = [  # 이름과 배열을 짝으로 모아 출력과 저장을 같은 순서로 돌린다
    ("검정", black),  # 첫 장은 검정 캔버스다
    ("회색", gray),  # 둘째 장은 회색 캔버스다
    ("계단", steps),  # 셋째 장은 밝기 계단이다
    ("CCTV", cctv),  # 넷째 장은 가짜 CCTV 바닥이다
]

for name, image in canvases:  # 네 장을 앞에서부터 한 장씩 본다
    print(f"{name} {image.shape} {image.dtype} {image.min()} {image.max()}")  # 이름, 크기, 자료형, 최소, 최대를 한 줄로 출력한다

print(steps)  # 계단 값이 0부터 224까지 32씩인지 표로 확인한다

for index, (name, image) in enumerate(canvases, start=1):  # 네 장을 한 창의 칸에 나눠 담는다
    plt.subplot(2, 2, index)  # 2행 2열 중 이번 칸을 고른다
    plt.imshow(image, cmap="gray", vmin=0, vmax=255)  # 0은 검정, 255는 흰색으로 고정해 그 칸에 그린다
    plt.title(name)  # 칸 위에 배열 이름을 붙인다

plt.show()  # 네 장을 담은 창을 한 번만 연다

for name, image in canvases:  # 창으로 본 뒤 같은 순서로 파일에 남긴다
    plt.imsave(f"canvas_{name}.png", image, cmap="gray", vmin=0, vmax=255)  # 같은 밝기 기준으로 canvas_이름.png에 저장한다
