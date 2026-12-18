import numpy as np
import cv2
img = cv2.imread("data/cctv_day.png")
polygon = np.array([[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]], dtype=np.int32)

color = img.copy()
cv2.fillPoly(color, [polygon], (0, 0, 255)) # 사본에 구역을 빨강으로 채운다
view = cv2.addWeighted(color, 0.3, img, 0.7, 0) # 색칠한 사본 30% + 원본 70%
x, y = 225, 180 # 구역 안 바닥
print("원본:", img[y, x])
print("색칠:", color[y, x])
print("섞은 결과:", view[y, x])
print("구역 밖은 그대로인가:", (view[0:100] == img[0:100]).all())
cv2.imwrite("zone_blend.png", view)