# CONTOURS.PY — 밝은 영역의 바깥 윤곽선 찾기
from pathlib import Path  # 실행하는 폴더가 달라도 같은 사진을 찾는다.

import cv2  # 사진에서 밝은 영역을 찾고 외곽선을 그린다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 올라가 data 폴더를 찾는다.
path = data / "cctv_noise.png"  # 잡음이 있는 CCTV 사진의 위치를 정한다.
gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 밝기를 비교하려고 흑백으로 읽는다.
if gray is None:  # 사진이 제대로 열렸는지 확인한다.
    raise FileNotFoundError(path)  # 확인할 파일 경로를 알려 준다.
blur = cv2.medianBlur(gray, 5)  # 주변 5×5칸의 중앙값으로 점 잡음을 줄인다.
_, bright = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY)  # 200보다 밝은 칸만 흰색으로 만든다.

# RETR_EXTERNAL은 가장 바깥 윤곽만 찾고 CHAIN_APPROX_SIMPLE은 직선 구간의 양 끝점만 남긴다.
contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 윤곽선 목록만 받고 계층 정보는 생략한다.
print("영역 수:", len(contours))  # 찾은 바깥 윤곽선이 몇 개인지 출력한다.
for i, c in enumerate(contours, 1):  # 각 윤곽선에 1번부터 번호를 붙인다.
    area = cv2.contourArea(c)  # 윤곽선 점들을 이은 다각형의 넓이를 구한다.
    x, y, w, h = cv2.boundingRect(c)  # 축에 평행한 최소 사각형의 왼쪽 위 좌표와 폭, 높이를 구한다.
    print(f"{i}번 넓이 {area} 사각형 {(x, y, w, h)} 윤곽선 점 {len(c)}개")  # 넓이와 사각형, 저장된 점 수를 출력한다.

view = cv2.imread(str(path))  # 빨간 선을 그리기 위해 원본을 컬러로 다시 읽는다.
if view is None:  # 컬러 사진도 제대로 열렸는지 확인한다.
    raise FileNotFoundError(path)  # 읽지 못한 파일의 경로를 표시한다.
cv2.drawContours(view, contours, -1, (0, 0, 255), 2)  # -1은 모든 윤곽선, BGR 빨강, 두께 2픽셀이다.
output = Path(__file__).resolve().parent / "data/contours.png"
output.parent.mkdir(parents=True, exist_ok=True)  # 결과를 data에 따로 저장해 원본을 유지한다.
if not cv2.imwrite(str(output), view):  # 결과 그림이 저장됐는지 확인한다.
    raise OSError(f"저장 실패: {output}")  # 저장하지 못한 경로를 알려 준다.
