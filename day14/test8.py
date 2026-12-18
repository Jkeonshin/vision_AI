# ZONECOLOR.PY
import numpy as np
import cv2

img = cv2.imread("data/cctv_day.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
vest = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))

zone = np.zeros(img.shape[:2], dtype=np.uint8)
polygon = np.array([[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]], dtype=np.int32)
cv2.fillPoly(zone, [polygon], 255)

both = cv2.bitwise_and(vest, zone) # 조끼 색이면서 구역 안
in_count = cv2.countNonZero(both)
area = cv2.countNonZero(zone)
print("화면 전체 조끼 색:", cv2.countNonZero(vest))
print("구역 안 조끼 색:", in_count)
print("구역 안 비율:", round(in_count / area * 100, 1), "%")
print("구역 안 평균 색(H, S, V):", [round(v) for v in cv2.mean(hsv, mask=zone)[:3]])