# 조끼 마스크의 점과 구멍 정리
# 목표: 모폴로지 연산의 종류와 순서를 바꿔 보고, 조끼 모양을 지키면서 잡음을 없애는 방법을 고른다
# 문제
# 사용할 것 cv2.inRange, np.ones · cv2.morphologyExMORPHOPEN, MORPHCLOSE · cv2.countNonZero, def, for문
# ① scoremask 함수 : 조끼 안에서 찾은 칸 수와 조끼 밖에서 잡힌 칸 수 반환
# ② OPEN 커널 크기 3, 9, 17을 적용해 비교
# ③ CLOSE만 적용했을 때와 OPEN 다음 CLOSE를 적용했을 때 비교
# ④ 커널이 너무 크면 어떤 문제가 생기는지 결과로 확인
# ⑤ 가장 좋은 마스크를 cleanmask.png로 저장
# 확인: OPEN 3 다음 CLOSE 5는 조끼 1560 / 1560, 조끼 밖 0 OPEN 17은 조끼를 모두 지운다

# ■ 출력 예
#   원래 마스크: (1504, 88)
#   OPEN 3: (1498, 0)
#   OPEN 9: (567, 0)
#   OPEN 17: (0, 0)
#   CLOSE 5만: (1560, 88)
#   OPEN 3 → CLOSE 5: (1560, 0)
#   정리: 커널이 크면 구멍 난 조끼부터 깎이고, 조끼 폭(16칸)을 넘으면 모두 사라진다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path  # 현재 실행 중인 파일에서 프로젝트 경로를 찾는다.

import numpy as np  # HSV 범위와 커널을 배열로 만든다.
import cv2  # 색상 추출과 모폴로지 연산에 쓴다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 올라가 data를 찾는다.
img = cv2.imread(str(data / "cctv_noise.png"))  # 잡음이 섞인 사진을 읽는다.
if img is None:  # 사진이 없으면 변환하기 전에 멈춘다.
    raise FileNotFoundError(data / "cctv_noise.png")  # 확인할 경로를 알려 준다.
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상, 채도, 밝기로 나눈다.
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 주황색 범위만 흰색으로 표시한다.
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]  # 두 조끼의 왼쪽 위와 오른쪽 아래 경계다.


def scoremask(result):                                                    # 조끼 안팎에서 검출된 픽셀 수를 구한다.
    inside = 0                                                            # 두 조끼 안에서 찾은 픽셀 수를 합산한다.
    for x1, y1, x2, y2 in vests:                                           # 조끼 두 벌의 좌표를 하나씩 가져온다.
        inside += cv2.countNonZero(result[y1:y2, x1:x2])                   # 조끼 영역을 잘라 흰 픽셀만 센다.
    outside = cv2.countNonZero(result) - inside                            # 전체에서 조끼 안을 빼서 조끼 밖 검출 수를 구한다.
    return inside, outside                                                # 조끼 안과 밖의 검출 수를 순서대로 반환한다.


print(f"원래 마스크: {scoremask(mask)}")                                    # 보정하기 전의 결과를 출력한다.
opened = {}                                                               # 커널 크기별 OPEN 결과를 보관한다.
for size in (3, 9, 17):                                                    # 세 가지 커널 크기를 차례로 비교한다.
    kernel = np.ones((size, size), dtype=np.uint8)                         # 현재 크기의 정사각형 커널을 만든다.
    opened[size] = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)            # 원래 마스크에서 커널보다 작은 흰 점을 줄인다.
    print(f"OPEN {size}: {scoremask(opened[size])}")                        # 커널별 조끼 안팎의 검출 수를 출력한다.

close_kernel = np.ones((5, 5), dtype=np.uint8)                              # 작은 구멍을 메울 5×5 커널을 만든다.
close_only = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, close_kernel)           # 원래 마스크에 CLOSE만 적용한다.
print(f"CLOSE 5만: {scoremask(close_only)}")                                # CLOSE만으로는 조끼 밖에 잡음이 얼마나 남는지 확인한다.

clean_mask = cv2.morphologyEx(opened[3], cv2.MORPH_CLOSE, close_kernel)      # OPEN 3으로 점을 없앤 뒤 CLOSE 5로 구멍을 메운다.
print(f"OPEN 3 → CLOSE 5: {scoremask(clean_mask)}")                         # 두 연산을 순서대로 적용한 결과를 출력한다.
print("정리: OPEN 17에서는 두 조끼 모두 17×17이 온전히 흰 곳이 없어 사라진다.")  # 폭과 내부 구멍을 함께 본다.

output = Path(__file__).resolve().parent / "data/cleanmask.png"
output.parent.mkdir(parents=True, exist_ok=True)  # 가장 좋은 조합의 마스크를 data에 저장한다.
if not cv2.imwrite(str(output), clean_mask):  # 저장이 성공했는지 확인한다.
    raise OSError(f"저장 실패: {output}")  # 저장하지 못한 경로를 알려 준다.
