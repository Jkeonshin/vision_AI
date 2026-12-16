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


from pathlib import Path
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# 현재 파이썬 파일과 같은 폴더에 있는 이미지 불러오기
BASE_DIR = Path(__file__).resolve().parent
PATH = Path(image_path("cctv_day.png"))

# ① 사진 불러오기 및 이미지 정보 확인
with Image.open(PATH) as source:
    img = np.array(source.convert("RGB"))

print(img.shape, img.dtype)
print(f"가로 {img.shape[1]} × 세로 {img.shape[0]}")

# ② 작업자 안전모와 조끼의 RGB 픽셀값 확인
helmet = img[112, 70]  # [세로 좌표, 가로 좌표]
vest = img[140, 70]
print("안전모:", helmet, "/ 조끼:", vest)

# ③ 빨강 채널만 추출하기
red = img[:, :, 0]
print("빨강 채널:", red.shape)

# ④ 컬러 이미지를 흑백 이미지로 변환하기
weights = np.array([0.299, 0.587, 0.114])
gray = (img * weights).sum(axis=2).astype(np.uint8)

# ⑤ 흑백 반전 및 밝은 픽셀 찾기
reverse = 255 - gray
mask = gray >= 200
bright = np.where(mask, gray, 0)

count = mask.sum()
ratio = mask.mean() * 100
print(f"밝은 픽셀 {count}개 ({ratio:.1f}%)")

# ⑥ 세 장의 이미지를 가로로 연결하고 저장하기
compare = np.hstack([gray, reverse, bright])
print("비교 화면:", compare.shape)

output = Path("compare.png")
plt.imsave(output, compare, cmap="gray", vmin=0, vmax=255)
print("저장 완료:", output)
