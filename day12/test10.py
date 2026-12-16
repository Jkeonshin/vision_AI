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


#  밝은 픽셀 기준값 실험표
# 목표: CCTV 사진을 흑백으로 바꾼 뒤 밝기 기준값을 바꿔 가며 화면·위험구역의 밝은 픽셀 수를 표로 기록하고, 알맞은
# 기준을 고른다
# 문제
# 💡 힌트
# 사용할 것
# 흑백 변환 가중치 sumaxis2
# 2차원 슬라이싱ROI, 비교 마스크, sum
# for문, f string 표 출력
# np.where, plt.imsave    
# 할 일
# ① cctvday.png 흑백 uint8, 위험구역130224행, 180309열 잘라내기
# ② 기준값 150, 180, 200, 230, 250 마다 : 화면 전체 / 위험구역 안 / 구역 밖 밝은 픽셀 수
# ③ 결과를 표 모양으로 출력 기준 전체 구역 안 구역 밖
# ④ 구역 안 밝은 픽셀이 처음으로 200개 미만이 되는 기준값 찾기 노란 테두리가 빠지는 지점
# ⑤ 기준 200 결과 화면 밝은 곳만 저장 bright200.png
# ⑥ 운영 메모 구역 밖 밝은 픽셀의 정체와 기준값 선택 이유 한 줄
# • 구역 안 개수 roi t.sum, 구
# 역 밖 전체 구역 안
# • 표 정렬은 f값:6 처럼 폭을 준다
# • 처음 한 번만 기록하려면 first
# None 으로 두고 if first is None 일 때
# 만 저장
# • 창문 위쪽 오른편 이 왜 계속 잡히는
# 지 사진과 비교해 본다

# 출력 예
# 밝은 픽셀 기준값 실험표 주어진 데이터로 아래처럼 출력되면 완성 정답 코드 실행 결과
# 주어진 데이터 출력 예
# PATH = image_path("cctv_day.png")
# ZONE = (130, 225, 180, 310) THRESHOLDS = [150, 180, 200, 230, 250]
# # y1, y2, x1, x2 (위험구역)
# # ── 출력 예──
# 화면 (240, 320), 위험구역 (95, 130)
# 기준 | 전체 | 구역 안 | 구역 밖
# 150 | 22226 | 1415 | 20811
# 180 | 5738 | 1398 | 4340
# 200 | 3009 | 121 | 2888
# 230 | 3008 | 120 | 2888
# 250 | 298 | 5 | 293
# 구역 안 200개 미만이 되는 첫 기준: 200
# 저장: bright_200.png
# [운영 메모] 구역 밖 밝은 픽셀 대부분은 창문 빛이다. 200은 안전모를 잡으면서 노란 테두리를 빼는 값이지만, 창문은 기준값만으로는 못 거른
# 다. 

from pathlib import Path  # 실행 위치와 관계없이 사진과 저장 파일의 경로를 정하기 위해 불러온다.
from PIL import Image  # CCTV 사진을 열고 RGB 형식으로 읽기 위해 불러온다.
import numpy as np  # 사진을 배열로 바꾸고 픽셀의 밝기를 계산하기 위해 불러온다.
import matplotlib.pyplot as plt  # 밝은 부분만 남긴 결과를 이미지 파일로 저장하기 위해 불러온다.

BASE_DIR = Path(__file__).resolve().parent  # 현재 파이썬 파일이 들어 있는 폴더의 경로를 구한다.
PATH = Path(image_path("cctv_day.png"))  # 같은 폴더에 실제로 있는 CCTV 사진의 경로를 지정한다.
ZONE = (130, 225, 180, 310)  # 위험구역의 시작 행, 끝 행, 시작 열, 끝 열을 저장한다.
THRESHOLDS = [150, 180, 200, 230, 250]  # 밝은 픽셀을 구분할 다섯 가지 기준값을 준비한다.

with Image.open(PATH) as source:  # 사진 파일을 열고 읽기가 끝나면 자동으로 닫는다.
    img = np.array(source.convert("RGB"))  # 사진을 빨강, 초록, 파랑 세 채널의 배열로 바꾼다.
weights = np.array([0.299, 0.587, 0.114])  # RGB 채널마다 흑백 밝기에 반영할 가중치를 정한다.
gray = (img * weights).sum(axis=2).astype(np.uint8)  # 채널별 가중치를 곱해 더하고 흑백 uint8 배열로 바꾼다.
y1, y2, x1, x2 = ZONE  # 위험구역 좌표를 행과 열의 시작 및 끝 위치로 나누어 담는다.
roi = gray[y1:y2, x1:x2]  # 끝 위치는 제외하므로 130~224행과 180~309열을 잘라낸다.

print(f"화면 {gray.shape}, 위험구역 {roi.shape}")  # 전체 흑백 화면과 잘라낸 위험구역의 크기를 출력한다.
print(f"{'기준':>6} | {'전체':>6} | {'구역 안':>6} | {'구역 밖':>6}")  # 각 열의 출력 폭을 지정해 표의 제목을 출력한다.
first = None  # 구역 안 밝은 픽셀이 처음 200개 미만이 되는 기준값을 아직 찾지 않은 상태로 둔다.
for t in THRESHOLDS:  # 준비한 기준값을 작은 값부터 하나씩 적용한다.
    total = (gray >= t).sum()  # 화면 전체에서 밝기가 기준값 이상인 픽셀의 개수를 센다.
    inside = (roi >= t).sum()  # 위험구역 안에서 밝기가 기준값 이상인 픽셀의 개수를 센다.
    outside = total - inside  # 전체 개수에서 구역 안 개수를 빼서 구역 밖 개수를 구한다.
    print(f"{t:6} | {total:6} | {inside:6} | {outside:6}")  # 기준값과 세 가지 픽셀 개수를 열에 맞춰 출력한다.
    if first is None and inside < 200:  # 아직 기록하지 않았고 구역 안 개수가 처음 200개 미만이면 실행한다.
        first = t  # 현재 기준값을 기록하고 다음 반복에서는 바꾸지 않는다.

if first is None:  # 다섯 기준값 모두에서 구역 안 밝은 픽셀이 200개 이상인 경우를 처리한다.
    print("구역 안 200개 미만이 되는 기준 없음")  # 조건에 맞는 기준값을 찾지 못했다고 출력한다.
else:  # 조건에 맞는 첫 기준값을 찾은 경우를 처리한다.
    print(f"구역 안 200개 미만이 되는 첫 기준: {first}")  # 처음 기록한 기준값을 출력한다.

bright = np.where(gray >= 200, gray, 0).astype(np.uint8)  # 밝기 200 이상은 원래 밝기를 유지하고 나머지는 검정으로 바꾼다.
output = Path("bright_200.png")  # 문제의 출력 예에 맞춰 결과 파일의 이름과 저장 위치를 정한다.
plt.imsave(output, bright, cmap="gray", vmin=0, vmax=255)  # 밝기 범위를 0~255로 고정해 흑백 결과 이미지를 저장한다.
print(f"저장: {output.name}")  # 저장한 결과 이미지의 파일 이름을 출력한다.
print("[운영 메모] 구역 밖 밝은 픽셀 대부분은 오른쪽 위 창문 빛이다. 기준 200은 안전모를 남기면서 노란 테두리를 제외하려는 값이며, 창문을 거르려면 위험구역 조건도 함께 사용해야 한다.")  # 사진과 기준값 실험의 의미를 한 줄로 설명한다.

