import numpy as np
import cv2

img = cv2.imread("data/cctv_day.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower = np.array([5, 120, 120]) # H, S, V 하한
upper = np.array([20, 255, 255]) # H, S, V 상한
mask = cv2.inRange(hsv, lower, upper) # 세 값이 모두 범위 안이면 255
print(mask.shape, mask.dtype, np.unique(mask))
print("조끼 픽셀", hsv[140, 70], "→", mask[140, 70])
print("바닥 픽셀", hsv[220, 100], "→", mask[220, 100])
print("노란 선", hsv[101, 100], "→", mask[101, 100])
cv2.imshow("mask", mask)
cv2.waitKey(0)
cv2.destroyAllWindows()