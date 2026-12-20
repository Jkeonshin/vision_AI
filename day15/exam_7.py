# 목표: 잡음 제거 방법 4가지를 같은 기준으로 평가하고, 가장 적은 단계로 정답과 일치하는 방법을 고른다
# 문제
# • 사용할 것
# cv2.medianBlur(221), cv2.morphologyEx
# 함수, 문자열 리스트로 단계 정하기, in Cv2.findContours, cv2.contourArea, 딕셔너리
# • 할 일
# o make_mask(img, steps) 함수 : steps에 'median'이 있으면 색 추출 전에 중앙값 블러(5), open'과
# 'close'가 있으면 색 추출 후에 적용
# ② 방법 4가지마다 영역 수, 조끼 채움 비율(%), 조끼 밖 픽셀 출력
# ③ 영역 2개, 채움 99% 이상, 조끼 밖 0이면 '통과'
# ④ 통과한 방법 중 단계가 가장 적은 것 출력
# ⑤ 블러만 했을 때 남는 문제를 한 줄로 출력


#_ 출력 예 -
# 그대로: 영역 24개 채움 96.4% 조끼 밖 88-
# 블러만: 영역 9개 채움 98.9% 조끼 밖 35-
# OPEN만: 영역 2개 채움 96.0% 조끼 밖 0-
# OPEN+CLOSE: 영역 2개 채움 100.0% 조끼 밖 0 통과 
# 선택: OPEN+CLOSE
# 정리: 블러만 하면 2x2 주황 얼룩이 일부 남고 조끼 모서리가 둥글게 깎인다.


import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)
methods = {"그대로": [], "블러만": ["median"], "OPEN만": ["open"],
           "OPEN+CLOSE": ["open", "close"]}
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# 여기에 코드를 작성하세요
if img is None:                                                          # 실습 사진을 정상적으로 읽었는지 확인한다.
    raise FileNotFoundError("data/cctv_noise.png를 읽지 못했습니다.")       # 읽지 못한 파일의 경로를 알린다.


def make_mask(img, steps):                                                # 지정한 단계로 조끼 색 마스크를 만든다.
    if "median" in steps:                                                 # 중앙값 블러가 필요한 방법인지 확인한다.
        img = cv2.medianBlur(img, 5)                                       # 색상 추출 전에 5×5 중앙값 블러를 적용한다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                             # 색상 범위를 비교할 수 있게 HSV로 변환한다.
    mask = cv2.inRange(hsv, LOWER, UPPER)                                  # 주어진 조끼 색 범위의 픽셀을 흰색으로 표시한다.

    if "open" in steps:                                                   # 점 잡음을 없애는 단계가 있는지 확인한다.
        kernel = np.ones((3, 3), dtype=np.uint8)                           # OPEN에 사용할 3×3 커널을 만든다.
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)               # 색 마스크에서 작은 흰 점을 줄인다.
    if "close" in steps:                                                  # 구멍을 메우는 단계가 있는지 확인한다.
        kernel = np.ones((5, 5), dtype=np.uint8)                           # CLOSE에 사용할 5×5 커널을 만든다.
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)              # 색 마스크의 작은 검은 구멍을 메운다.
    return mask                                                           # 선택한 처리를 마친 마스크를 반환한다.


vest_area = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in vests)          # 두 조끼 영역의 전체 픽셀 수를 구한다.
passed = []                                                               # 통과한 방법의 이름을 모은다.
for name, steps in methods.items():                                       # 주어진 네 방법을 같은 기준으로 비교한다.
    mask = make_mask(img, steps)                                          # 현재 방법으로 조끼 색 마스크를 만든다.
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 마스크에서 바깥 윤곽선을 찾는다.
    areas = [cv2.contourArea(contour) for contour in contours]             # 윤곽선의 넓이를 계산하고 넓이 0인 점 잡음도 목록에 둔다.
    region_count = len(areas)                                             # 점 잡음을 포함한 연결 영역의 개수를 센다.
    inside = sum(cv2.countNonZero(mask[y1:y2, x1:x2]) for x1, y1, x2, y2 in vests)  # 조끼 두 벌 안에서 흰 픽셀을 센다.
    fill_rate = inside / vest_area                                        # 조끼 전체 픽셀 중 흰색으로 채워진 비율을 구한다.
    outside = cv2.countNonZero(mask) - inside                             # 마스크 전체에서 조끼 안을 빼 조끼 밖 검출 수를 구한다.

    if region_count == len(vests) and fill_rate >= 0.99 and outside == 0:   # 영역 수와 채움 비율, 조끼 밖 검출 수를 확인한다.
        passed.append(name)                                                # 세 조건을 모두 충족한 방법을 저장한다.
        marker = " 통과"                                                  # 출력 줄 끝에 통과 표시를 붙인다.
    else:                                                                  # 조건을 충족하지 못한 방법의 경우다.
        marker = "-"                                                      # 출력 예의 제외 표시를 사용한다.
    print(f"{name}: 영역 {region_count}개 채움 {fill_rate:.1%} 조끼 밖 {outside}{marker}")  # 방법별 평가 결과를 출력한다.

if passed:                                                                 # 통과한 방법이 하나 이상인지 확인한다.
    selected = min(passed, key=lambda name: len(methods[name]))            # 통과한 방법 중 처리 단계가 가장 적은 것을 고른다.
    print(f"선택: {selected}")                                             # 최종 방법을 출력한다.
else:                                                                      # 통과한 방법이 없는 경우다.
    print("선택: 통과한 방법 없음")                                         # 선택할 방법이 없음을 알린다.

print("정리: 블러만 하면 2x2 주황 얼룩이 일부 남고 조끼 모서리가 둥글게 깎인다.")  # 블러만 적용했을 때 남는 한계를 설명한다.
