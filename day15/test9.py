# AREAFILTER.PY — 주황색 영역 중 넓이가 100 이상인 곳에 박스 그리기
from pathlib import Path  # 실행 위치와 관계없이 사진을 찾는다.

import numpy as np  # 색 범위를 숫자 배열로 만든다.
import cv2  # 색을 추출하고 윤곽선과 사각형을 구한다.

MIN_AREA = 100  # 윤곽선 넓이가 100 이상인 영역을 남긴다.
data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 위로 올라가 data를 찾는다.
path = data / "cctv_noise.png"  # 잡음이 있는 원본 사진의 위치를 정한다.
img = cv2.imread(str(path))  # 컬러 사진을 BGR 순서로 읽는다.
if img is None:  # 사진을 읽지 못했으면 여기서 멈춘다.
    raise FileNotFoundError(path)  # 확인할 파일 경로를 알려 준다.
view = img.copy()  # 원본을 보존하고 사본에 박스를 그린다.
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상, 채도, 밝기로 나눠 본다.
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 조끼와 비슷한 주황색만 흰색으로 만든다.
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 흰 영역의 바깥 윤곽선을 찾는다.

kept = 0  # 넓이 기준을 통과한 영역 수를 0부터 센다.
for c in contours:  # 윤곽선을 하나씩 꺼낸다.
    area = cv2.contourArea(c)  # 현재 윤곽선이 둘러싼 넓이를 구한다.
    if area < MIN_AREA:  # 넓이가 100보다 작은지 확인한다.
        continue  # 작으면 아래 작업을 건너뛰고 다음 윤곽선으로 넘어간다.

    kept += 1  # 통과한 영역마다 한 번씩 더한다.
    x, y, w, h = cv2.boundingRect(c)  # 왼쪽 위 좌표와 가로, 세로 길이를 구한다.
    cv2.rectangle(view, (x, y), (x + w - 1, y + h - 1), (0, 255, 0), 2)  # 끝점도 포함하므로 폭과 높이에서 1을 뺀다.
    print(f"통과: 넓이 {area} 위치 {(x, y)} 크기 {w}*{h}")  # 통과한 영역의 정보를 한 줄씩 출력한다.

print(f"전체 {len(contours)}개 중 {kept}개 통과")  # 반복이 끝나면 합계를 한 번만 출력한다.
output = Path(__file__).resolve().parent / "data/boxes.png"
output.parent.mkdir(parents=True, exist_ok=True)  # 결과 사진을 data 폴더에 저장한다.
if not cv2.imwrite(str(output), view):  # 초록 박스를 모두 그린 사진이 저장됐는지 확인한다.
    raise OSError(f"저장 실패: {output}")  # 저장에 실패한 경로를 알려 준다.
