# 빨강은범위가두개
# H는 0과 179가 이어져 있다 ㎿ 빨강은 양 끝을 따로 찾아 bitwise㏇or로 합친다
# RED㏇RANGE.PY
import numpy as np
import cv2

colors = np.zeros((1, 4, 3), dtype=np.uint8) # 픽셀 4개짜리 그림
colors[0] = [[0, 0, 255], [40, 0, 230], # 빨강, 자주색이 도는 빨강
[0, 128, 255], [255, 0, 0]] # 주황, 파랑 (B, G, R)
hsv = cv2.cvtColor(colors, cv2.COLOR_BGR2HSV)
print("H 값:", hsv[0, :, 0])

low = cv2.inRange(hsv, np.array([0, 120, 120]), np.array([4, 255, 255]))
high = cv2.inRange(hsv, np.array([170, 120, 120]), np.array([179, 255, 255]))
red = cv2.bitwise_or(low, high) # 둘 중 하나라도 255면 255

print("앞쪽 범위:", low[0])
print("뒤쪽 범위:", high[0])
print("합친 결과:", red[0])