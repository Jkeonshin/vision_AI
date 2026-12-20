#  Canny와 윤곽선 비교

#  같은 사진에서 Canny 경계와 윤곽선을 각각 구해, 알 수 있는 것과 알 수 없는 것을 비교한다
# 문제
# 사용할 것 cv2.medianBlur, cv2.Canny, cv2.threshold · cv2.findContours, cv2.contourArea, cv2.boundingRect ·
# cv2.drawContours, np.hstack, cv2.cvtColorGRAY2BGR
# ① 사진을 흑백으로 읽어 중앙값 블러 적용
# ② Canny100, 200로 경계 픽셀 수 출력
# ③ 임계값 200으로 이진화하고 윤곽선을 찾아 영역마다 넓이와 사각형 출력
# ④ 왼쪽은 Canny, 오른쪽은 윤곽선을 그린 사진으로 이어 붙여 저장
# ⑤ 물체의 개수와 위치를 알려면 어느 쪽을 써야 하는지 한 줄로 출력
# 확인: Canny 경계 3146픽셀, 윤곽선 3개 창문 1개, 안전모 2개

#  ■ 출력 예
#   Canny 경계 픽셀: 3146
#   윤곽선: 3 개
#     넓이 91.0 사각형 (192, 150, 12, 10)
#     넓이 135.5 사각형 (63, 108, 14, 12)
#     넓이 2663.0 사각형 (230, 10, 70, 40)
#   정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)

# 여기에 코드를 작성하세요
if img is None or gray is None:                                          # 컬러와 흑백 사진이 모두 읽혔는지 확인한다.
    raise FileNotFoundError("data/cctv_noise.png를 읽지 못했습니다.")       # 사진을 읽지 못하면 파일 경로를 알린다.

blurred = cv2.medianBlur(gray, 5)                                         # 5×5 중앙값 블러로 점 잡음을 줄인다.
edges = cv2.Canny(blurred, 100, 200)                                      # 낮은 임계값 100과 높은 임계값 200으로 경계를 찾는다.
edge_count = cv2.countNonZero(edges)                                     # 경계로 표시된 흰 픽셀을 센다.
print(f"Canny 경계 픽셀: {edge_count}")                                   # Canny 경계 픽셀 수를 출력한다.

_, binary = cv2.threshold(blurred, 200, 255, cv2.THRESH_BINARY)            # 밝기가 200보다 큰 부분만 흰색으로 바꾼다.
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 흰 영역의 바깥 윤곽선만 찾는다.
print(f"윤곽선: {len(contours)} 개")                                      # 찾은 윤곽선의 개수를 출력한다.
for contour in contours:                                                 # 윤곽선마다 넓이와 위치를 구한다.
    area = cv2.contourArea(contour)                                       # 윤곽선이 둘러싼 영역의 넓이를 구한다.
    rect = cv2.boundingRect(contour)                                      # 영역을 감싸는 사각형의 x, y, 너비, 높이를 구한다.
    print(f"  넓이 {area:.1f} 사각형 {rect}")                             # 예시 형식에 맞춰 넓이와 사각형을 출력한다.

edge_view = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)                        # 컬러 사진과 이어 붙일 수 있게 경계 영상을 3채널로 바꾼다.
contour_view = img.copy()                                                 # 윤곽선을 그릴 컬러 사진 사본을 만든다.
cv2.drawContours(contour_view, contours, -1, (0, 255, 0), 2)              # 사본 위에 모든 윤곽선을 초록색으로 그린다.
comparison = np.hstack((edge_view, contour_view))                        # 왼쪽 Canny, 오른쪽 윤곽선 순서로 가로로 붙인다.
if not cv2.imwrite("canny_contours.png", comparison):                     # 비교 이미지를 현재 작업 폴더에 저장한다.
    raise OSError("canny_contours.png를 저장하지 못했습니다.")              # 이미지 저장에 실패하면 파일명을 알린다.

print("정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.")  # 두 방법으로 알 수 있는 내용을 정리한다.
