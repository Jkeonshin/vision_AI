from pathlib import Path  # 실행 위치가 바뀌어도 수업 사진을 찾는다.

import numpy as np  # 색 범위와 주변 픽셀을 살펴볼 틀을 만든다.
import cv2  # 사진에서 조끼 색을 찾고 잡음을 정리한다.

path = Path(__file__).resolve().parents[2] / "data" / "cctv_noise.png"  # 프로젝트의 data 폴더를 찾는다.
img = cv2.imread(str(path))  # 잡음이 섞인 사진을 BGR 순서로 읽는다.
if img is None:  # 사진이 열리지 않으면 변환 전에 멈춘다.
    raise FileNotFoundError(path)  # 확인할 파일 경로를 알려 준다.

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상, 채도, 밝기로 나눠서 본다.
lower = np.array([5, 120, 120])  # 주황색으로 볼 H, S, V의 최솟값이다.
upper = np.array([20, 255, 255])  # 세 값의 상한을 정한다.
mask = cv2.inRange(hsv, lower, upper)  # 세 조건을 모두 만족하는 픽셀만 흰색으로 만든다.

small = np.ones((3, 3), np.uint8)  # 주변을 3×3으로 살펴볼 틀이다.
large = np.ones((5, 5), np.uint8)  # 구멍을 메울 때는 5×5로 살펴본다.
opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, small)  # 깎고 부풀려 작은 흰 점을 없앤다.
closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, large)  # OPEN 결과를 부풀리고 깎아 작은 구멍을 메운다.

for name, m in [("원래", mask), ("OPEN", opened), ("OPEN+CLOSE", closed)]:  # 세 단계를 같은 기준으로 비교한다.
    first = m[120:170, 60:80]  # 첫 조끼를 행(y), 열(x) 순서로 자른다. 50×20칸이다.
    second = m[160:195, 190:206]  # 두 번째 조끼는 35×16칸이다.
    total = first.size + second.size  # 두 영역은 합쳐서 1,560칸이다.
    vest = cv2.countNonZero(first) + cv2.countNonZero(second)  # 두 영역 안의 흰 칸을 더한다.
    outside = cv2.countNonZero(m) - vest  # 화면 전체 흰 칸에서 조끼 안의 흰 칸을 뺀다.
    print(f"{name}: 조끼 {vest} / {total}, 조끼 밖 {outside}")  # 안쪽 검출 수와 바깥 잡음 수를 출력한다.
