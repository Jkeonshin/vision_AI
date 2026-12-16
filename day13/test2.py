# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 실행 위치와 관계없이 workspace/data를 찾는다.
_data = _file.parents[2] / "data"
if not _data.is_dir():  # work만 따로 복사한 경우
    _data = _file.parents[1] / "data"

def image_path(name):
    path = _data / name
    if not path.is_file():
        path = _file.parents[1] / "inputs" / name
    return str(path)


# ■ 문제  (x, y)로 적힌 지점의 픽셀을 읽고, 두 가지 박스 표기를 바꿔 화면 안에서만 구역을 잘라 낸다
#
# ■ 출력 예
#   안전모 (x=70, y=112) → [247 245 246]
#   조끼 (x=70, y=140) → [ 31 119 242]
#   창문 (x=250, y=30) → [240 249 245]
#   박스 1: (60, 106, 82, 200) → (94, 22, 3)
#   박스 2: (190, 148, 208, 217) → (69, 18, 3)
#   박스 3: (290, 190, 350, 260) → (50, 30, 3) ← 화면 밖 잘림
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2

# 주어진 데이터
img = cv2.imread(image_path("cctv_day.png"))
points = {"안전모": (70, 112), "조끼": (70, 140), "창문": (250, 30)}   # (x, y)
boxes = [(60, 106, 22, 94), (190, 148, 18, 69), (290, 190, 60, 70)]   # (x, y, w, h)

if img is None:                                                       # 이미지 파일을 읽지 못하면 원인을 알려 준다.
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")       # 이미지 없이 아래 작업을 진행하지 않도록 멈춘다.

height, width = img.shape[:2]                                          # 이미지의 높이와 너비를 차례대로 저장한다.

for name, (x, y) in points.items():                                    # 지점 이름과 (x, y) 좌표를 하나씩 꺼낸다.
    pixel = img[y, x]                                                 # 배열은 행, 열 순서이므로 y, x 순서로 픽셀을 읽는다.
    print(f"{name} (x={x}, y={y}) → {pixel}")                           # 지점 이름, 좌표, BGR 픽셀값을 출력한다.

for number, (x, y, w, h) in enumerate(boxes, start=1):                   # 박스마다 1부터 번호를 붙이고 위치와 크기를 꺼낸다.
    x1, y1, x2, y2 = x, y, x + w, y + h                               # (x, y, w, h)를 두 꼭짓점 (x1, y1, x2, y2)으로 바꾼다.
    left, right = max(0, min(x1, width)), max(0, min(x2, width))         # 가로 좌표가 이미지의 왼쪽과 오른쪽 경계를 넘지 않게 한다.
    top, bottom = max(0, min(y1, height)), max(0, min(y2, height))        # 세로 좌표가 이미지의 위쪽과 아래쪽 경계를 넘지 않게 한다.
    cropped = img[top:bottom, left:right]                              # 이미지 안에 들어오는 부분만 행, 열 순서로 잘라 낸다.
    print(f"박스 {number}: {(x1, y1, x2, y2)} → {cropped.shape}")         # 변환한 원래 박스 좌표와 실제 잘린 배열의 크기를 출력한다.
