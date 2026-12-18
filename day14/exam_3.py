# 실습. 다각형구역안의조끼색비율
# 목표: 다각형 위험구역과 통로에서 조끼 색이 차지하는 비율을 구해 구역별로 비교한다
# 16
# 문제
# 사용할 것 np.array㏙dtype㚍np.int32㏚, np.zeros, cv2.fillPoly · cv2.inRange, cv2.bitwise㏇and㏙마스크, 마스크㏚ · cv2.countNonZero,
# def, 딕셔너리 반복
# ① zone㏇mask㏙img, points㏚ 함수 : 꼭짓점으로 다각형 마스크 만들기
# ② 조끼 색 마스크 만들기
# ③ 구역마다 넓이, 구역 안 조끼 색 픽셀 수, 비율 출력
# ④ 어느 구역에도 속하지 않는 조끼 색 픽셀 수 출력
# ⑤ 구역 두 곳만 남긴 그림을 zones㏇only.png로 저장

# ■ 문제  다각형 위험구역과 통로에서 조끼 색이 차지하는 비율을 구해 구역별로 비교한다
#
# ■ 출력 예
#   위험구역 넓이 12366 조끼 색 560 (4.5%)
#   통로 넓이 17613 조끼 색 1000 (5.7%)
#   구역 밖 조끼 색: 0
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],
         "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}


def zone_mask(img, points):                                           # 꼭짓점으로 구역 마스크를 만드는 함수다.
    polygon = np.array(points, dtype=np.int32)                         # 꼭짓점 좌표를 OpenCV가 받는 정수 배열로 바꾼다.
    mask = np.zeros(img.shape[:2], dtype=np.uint8)                     # 원본과 높이와 너비가 같은 검은 마스크를 만든다.
    cv2.fillPoly(mask, [polygon], 255)                                 # 다각형 안쪽과 경계의 픽셀을 255로 채운다.
    return mask                                                       # 완성한 구역 마스크를 돌려준다.


if img is None:                                                       # 원본 사진이 정상적으로 읽혔는지 확인한다.
    raise FileNotFoundError("이미지를 읽을 수 없습니다: data/cctv_day.png")  # 읽지 못한 파일 경로를 알려준다.

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                             # 원본 사진을 BGR에서 HSV로 변환한다.
lower = np.array([5, 120, 120], dtype=np.uint8)                         # 조끼 색으로 판단할 HSV 최솟값을 정한다.
upper = np.array([20, 255, 255], dtype=np.uint8)                       # 조끼 색으로 판단할 HSV 최댓값을 정한다.
vest_mask = cv2.inRange(hsv, lower, upper)                            # 조끼 색 범위에 들어오는 픽셀을 255로 표시한다.

all_zones = np.zeros(img.shape[:2], dtype=np.uint8)                    # 두 구역을 합칠 검은 마스크를 만든다.
for name, points in zones.items():                                    # 위험구역과 통로를 차례로 확인한다.
    mask = zone_mask(img, points)                                     # 현재 구역의 다각형 마스크를 만든다.
    area = cv2.countNonZero(mask)                                     # 현재 구역의 전체 픽셀 수를 센다.
    vest_in_zone = cv2.bitwise_and(vest_mask, mask)                    # 두 마스크가 모두 255인 픽셀만 남긴다.
    count = cv2.countNonZero(vest_in_zone)                            # 현재 구역 안의 조끼 색 픽셀 수를 센다.
    ratio = count / area                                             # 현재 구역 전체에서 조끼 색이 차지하는 비율을 구한다.
    print(f"{name} 넓이 {area} 조끼 색 {count} ({ratio:.1%})")           # 구역별 넓이와 검출 결과를 출력한다.
    all_zones = cv2.bitwise_or(all_zones, mask)                        # 현재 구역을 합친 마스크에 추가한다.

outside_zones = cv2.bitwise_not(all_zones)                            # 두 구역 모두에 속하지 않는 픽셀을 255로 표시한다.
vest_outside = cv2.bitwise_and(vest_mask, outside_zones)               # 구역 밖에서 검출된 조끼 색만 남긴다.
print(f"구역 밖 조끼 색: {cv2.countNonZero(vest_outside)}")               # 어느 구역에도 속하지 않는 조끼 색 픽셀을 출력한다.

zones_only = cv2.bitwise_and(img, img, mask=all_zones)                 # 두 구역 안의 원본 색을 남기고 바깥은 검게 만든다.
if not cv2.imwrite("zones_only.png", zones_only):                      # 결과를 PNG로 저장하고 성공 여부를 확인한다.
    raise OSError("이미지를 저장할 수 없습니다: zones_only.png")          # 저장에 실패한 파일 이름을 알려준다.
