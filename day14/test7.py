# fillPoly로 다각형 마스크 만들기
# 꼭짓점을 정수 배열int32로 바꿔 대괄호에 담아 넘긴다 순서대로 이은 안쪽이 채워진다
# POLYGONMASK.PY
import numpy as np
import cv2

img = cv2.imread("data/cctv_day.png")
h, w = img.shape[:2]
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]] 
polygon = np.array(points, dtype=np.int32) # 정수 배열로 바꾼다
zone = np.zeros((h, w), dtype=np.uint8) 
cv2.fillPoly(zone, [polygon], 255) # 검은 흑백 캔버스

# 다각형 안을 255로 채운다
print("배열 모양:", polygon.shape)
print("구역 안 (250, 150):", zone[150, 250])
print("잘린 모서리 (307, 133):", zone[133, 307])
print("구역 넓이:", cv2.countNonZero(zone), "픽셀")
inside = cv2.bitwise_and(img, img, mask=zone) 
cv2.imwrite("zone_only.png", inside)