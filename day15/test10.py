import json
import numpy as np
import cv2
with open("data/zone_config.json", encoding="utf-8") as f:
    config = json.load(f) # 14일차에 저장한 설정
polygon = np.array(config["polygons"]["위험구역"], dtype=np.int32)
img = cv2.imread("data/cctv_noise.png")
mask = cv2.inRange(cv2.cvtColor(img, cv2.COLOR_BGR2HSV),
    np.array([5, 120, 120]), np.array([20, 255, 255]))
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
zone = np.zeros(mask.shape, dtype=np.uint8)
cv2.fillPoly(zone, [polygon], 255)
inside = cv2.bitwise_and(mask, zone) # 구역 안만 남긴 다음 윤곽선
for name, m in [("화면 전체", mask), ("위험구역 안", inside)]:
    contours, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    print(name, len(contours), "개", [cv2.boundingRect(c) for c in contours])