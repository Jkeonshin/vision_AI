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


# ■ 문제  크기 변경·좌우 반전·180도 회전 후 작업자 안전모의 새 좌표를 계산하고, 다시 원본 좌표로 복원한다
#
# ■ 출력 예
#   원본: (70, 112) [247 245 246]
#   640 화면: (140, 224) [246 246 246]
#   좌우 반전: (249, 112) True
#   180도 회전: (249, 127) True
#   640 → 원본: True
#   반전 → 원본: True
#   180도 → 원본: True
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2                                                           # 이미지의 크기 변경, 반전, 회전에 사용할 OpenCV를 불러온다.

# 주어진 데이터
img = cv2.imread(image_path("cctv_day.png"))                                 # 작업 폴더의 data에서 원본 이미지를 읽는다.
x, y = 70, 112                       # 원본의 안전모 좌표

if img is None:                                                      # 이미지가 정상적으로 읽혔는지 확인한다.
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")      # 파일을 읽지 못했다면 안내 문구와 함께 멈춘다.

height, width = img.shape[:2]                                         # 원본 이미지의 높이와 너비를 저장한다.
print(f"원본: {(x, y)} {img[y, x]}")                                  # 안전모의 원본 좌표와 BGR 픽셀값을 출력한다.

new_width = 640                                                      # 확대할 이미지의 가로 크기를 640으로 정한다.
new_height = round(height * new_width / width)                        # 원본의 가로세로 비율에 맞춰 새 높이를 계산한다.
resized = cv2.resize(img, (new_width, new_height))                     # 기본 선형 보간으로 이미지의 크기를 바꾼다.
scale_x, scale_y = new_width / width, new_height / height              # 가로와 세로가 각각 몇 배로 바뀌었는지 계산한다.
resized_x, resized_y = round(x * scale_x), round(y * scale_y)           # 확대 비율을 곱해 새 화면의 안전모 좌표를 구한다.
print(f"640 화면: {(resized_x, resized_y)} {resized[resized_y, resized_x]}")  # 확대된 좌표와 보간으로 달라질 수 있는 픽셀값을 출력한다.

flipped = cv2.flip(img, 1)                                            # 원본 이미지를 좌우로 뒤집는다.
flipped_x, flipped_y = width - 1 - x, y                               # 가로 좌표만 반대쪽으로 옮기고 세로 좌표는 유지한다.
print(f"좌우 반전: {(flipped_x, flipped_y)} {(flipped[flipped_y, flipped_x] == img[y, x]).all()}")  # 반전된 지점의 픽셀이 원본과 같은지 확인한다.

rotated = cv2.rotate(img, cv2.ROTATE_180)                              # 원본 이미지를 180도 회전한다.
rotated_x, rotated_y = width - 1 - x, height - 1 - y                   # 가로와 세로 좌표를 모두 반대쪽으로 옮긴다.
print(f"180도 회전: {(rotated_x, rotated_y)} {(rotated[rotated_y, rotated_x] == img[y, x]).all()}")  # 회전된 지점의 픽셀이 원본과 같은지 확인한다.

resize_back = (round(resized_x / scale_x), round(resized_y / scale_y)) # 확대 좌표를 각 확대 비율로 나눠 원본 좌표로 되돌린다.
flip_back = (width - 1 - flipped_x, flipped_y)                         # 반전 좌표에 같은 반전 공식을 적용해 원본 좌표로 되돌린다.
rotate_back = (width - 1 - rotated_x, height - 1 - rotated_y)          # 회전 좌표의 가로와 세로를 다시 뒤집어 원본 좌표로 되돌린다.
print(f"640 → 원본: {resize_back == (x, y)}")                          # 크기 변경 후 복원한 좌표가 원본 좌표와 같은지 출력한다.
print(f"반전 → 원본: {flip_back == (x, y)}")                           # 좌우 반전 후 복원한 좌표가 원본 좌표와 같은지 출력한다.
print(f"180도 → 원본: {rotate_back == (x, y)}")                        # 180도 회전 후 복원한 좌표가 원본 좌표와 같은지 출력한다.
