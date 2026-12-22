# Canny로 경계 찾기
from pathlib import Path  # 실행 위치가 달라도 같은 사진을 찾는다.

import cv2  # 흑백 사진을 읽고 밝기가 급격히 바뀌는 경계를 찾는다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 올라가 data 폴더를 찾는다.
path = data / "cctv_noise.png"  # 흰 점과 검은 점이 섞인 사진이다.
gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 사진을 한 채널의 흑백 배열로 읽는다.
if gray is None:  # 사진을 읽지 못했는지 확인한다.
    raise FileNotFoundError(path)  # 어느 파일을 확인해야 하는지 알려 준다.
blur = cv2.medianBlur(gray, 5)  # 주변 5×5칸의 중앙값으로 점 잡음을 줄인다.

edge_raw = cv2.Canny(gray, 100, 200)  # 원본에서 바로 경계를 찾는다.
edge = cv2.Canny(blur, 100, 200)  # 같은 기준으로 블러 처리 후의 경계를 찾는다.
print("결과:", edge.shape, edge.dtype, "값", edge.min(), edge.max())  # 높이와 너비, 자료형, 최솟값과 최댓값을 확인한다.
print("블러 없이:", cv2.countNonZero(edge_raw))  # 원본에서 흰색으로 표시된 경계 픽셀을 센다.
print("블러 먼저:", cv2.countNonZero(edge))  # 블러 후 경계 픽셀 수를 비교한다.

for low, high in [(30, 80), (100, 200), (400, 800)]:  # 낮은 기준과 높은 기준을 한 쌍씩 꺼낸다.
    e = cv2.Canny(blur, low, high)  # 같은 사진에서 경계로 인정할 밝기 변화의 기준만 바꾼다.
    print((low, high), "경계 픽셀", cv2.countNonZero(e))  # 기준별로 남은 흰 픽셀 수를 출력한다.

output = Path(__file__).resolve().parent / "data/edge.png"
output.parent.mkdir(parents=True, exist_ok=True)  # 결과를 프로젝트의 data 폴더에 저장한다.
if not cv2.imwrite(str(output), edge):  # 반복문의 마지막 결과 대신 블러 후 100과 200을 적용한 경계를 저장한다.
    raise OSError(f"저장 실패: {output}")  # 저장하지 못한 파일의 경로를 알린다.
