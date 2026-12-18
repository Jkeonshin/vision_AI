# 실습. 낮과밤에맞는색범위찾기
# 목표: V 하한을 바꿔 가며 낮과 밤의 조끼 검출 결과를 비교하고, 두 사진에 함께 쓸 수 있는 값을 고른다
# 11
# 문제
# 사용할 것 cv2.cvtColor, cv2.inRange, cv2.countNonZero · 이중 for문, 리스트, 딕셔너리 · 슬라이싱, 비교 연산, f㎿string
# ① 낮·밤 사진의 조끼 픽셀㏙x㚍70, y㚍140㏚ HSV를 나란히 출력
# ② V 하한 120, 80, 40, 20마다 낮·밤 사진의 마스크 만들기
# ③ 조끼 두 벌㏙1560칸㏚ 중 찾은 칸 수와 조끼 밖에서 찾은 칸 수 출력
# ④ 낮과 밤 모두 조끼를 95㚠 이상 찾은 V 하한만 리스트에 모으기
# ⑤ 그중 가장 큰 값을 선택하고 이유를 한 줄로 출력
# # 확인: V 하한 120은 밤에 조끼를 하나도 못 찾고, 40은 낮과 밤 모두 찾는다

# ■ 문제  V 하한을 바꿔 가며 낮과 밤의 조끼 검출 결과를 비교하고, 두 사진에 함께 쓸 수 있는 값을 고른다
#
# ■ 출력 예
#   day 조끼 HSV [ 13 222 242]
#   night 조끼 HSV [ 14 236  80]
#   V 120 day   조끼 1560 / 1560 조끼 밖 0
#   V 120 night 조끼    0 / 1560 조끼 밖 0
#   V  80 day   조끼 1560 / 1560 조끼 밖 0
#   V  80 night 조끼  624 / 1560 조끼 밖 4
#   V  40 day   조끼 1560 / 1560 조끼 밖 0
#   V  40 night 조끼 1560 / 1560 조끼 밖 21
#   V  20 day   조끼 1560 / 1560 조끼 밖 0
#   V  20 night 조끼 1560 / 1560 조끼 밖 21
#   통과한 V 하한: [40, 20]
#   선택: 40 - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
photos = {"day": cv2.imread("data/cctv_day.png"), "night": cv2.imread("data/cctv_night.png")}
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)
v_list = [120, 80, 40, 20]                             # 시험할 V 하한
TOTAL = 1560                                           # 조끼 두 벌의 칸 수

# 여기에 코드를 작성하세요
hsv_photos = {}                                                        # HSV로 변환한 사진을 이름별로 담는다.
for name, img in photos.items():                                       # 주어진 낮과 밤 사진을 차례로 확인한다.
    if img is None:                                                    # 사진이 정상적으로 읽혔는지 확인한다.
        raise FileNotFoundError(f"이미지를 읽을 수 없습니다: data/cctv_{name}.png")  # 읽지 못한 사진을 알려준다.
    hsv_photos[name] = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)              # 사진을 BGR에서 HSV로 변환한다.
    print(f"{name} 조끼 HSV {hsv_photos[name][140, 70]}")                # x=70, y=140에 있는 조끼 픽셀의 HSV를 출력한다.

upper = np.array([20, 255, 255], dtype=np.uint8)                        # 모든 비교에서 같은 HSV 상한을 사용한다.
passed = []                                                            # 낮과 밤 모두 기준을 만족한 V 하한을 담는다.
for v_min in v_list:                                                   # 주어진 V 하한을 하나씩 시험한다.
    lower = np.array([5, 150, v_min], dtype=np.uint8)                    # H와 S 하한을 고정하고 V 하한만 바꾼다.
    vest_counts = {}                                                   # 이번 V 하한의 조끼 검출 수를 사진별로 담는다.
    for name, hsv in hsv_photos.items():                                # 같은 범위를 낮과 밤 사진에 각각 적용한다.
        mask = cv2.inRange(hsv, lower, upper)                           # HSV 범위에 들어온 픽셀을 255로 표시한다.
        x1, y1, x2, y2 = vests[0]                                       # 첫 번째 조끼 영역의 좌표를 꺼낸다.
        vest_one = cv2.countNonZero(mask[y1:y2, x1:x2])                  # 첫 번째 조끼에서 검출된 픽셀을 센다.
        x1, y1, x2, y2 = vests[1]                                       # 두 번째 조끼 영역의 좌표를 꺼낸다.
        vest_two = cv2.countNonZero(mask[y1:y2, x1:x2])                  # 두 번째 조끼에서 검출된 픽셀을 센다.
        vest_counts[name] = vest_one + vest_two                         # 두 조끼에서 검출된 픽셀 수를 합친다.
        outside = cv2.countNonZero(mask) - vest_counts[name]            # 전체 검출 수에서 조끼 안쪽 검출 수를 뺀다.
        print(f"V {v_min:3d} {name:5s} 조끼 {vest_counts[name]:4d} / {TOTAL} 조끼 밖 {outside}")  # 사진별 검출 수를 출력한다.
    if vest_counts["day"] / TOTAL >= 0.95 and vest_counts["night"] / TOTAL >= 0.95:  # 두 사진의 검출률이 모두 95% 이상인지 확인한다.
        passed.append(v_min)                                           # 조건을 만족한 V 하한을 리스트에 추가한다.

print(f"통과한 V 하한: {passed}")                                       # 기준을 만족한 V 하한을 출력한다.
if passed:                                                             # 통과한 후보가 있을 때만 값을 선택한다.
    selected = max(passed)                                             # 통과한 후보 중 가장 높은 V 하한을 고른다.
    print(f"선택: {selected} - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다")  # 선택한 값과 이유를 출력한다.
else:                                                                  # 기준을 만족한 후보가 없는 경우다.
    print("선택: 없음 - 낮과 밤 모두 조끼 검출률이 95% 이상인 V 하한이 없다")  # 선택할 수 없는 이유를 출력한다.

