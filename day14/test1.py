import cv2

for name in ["day", "night"]:
    img = cv2.imread(f"data/cctv_{name}.png")
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) # BGR → HSV (크기는 그대로)
    bgr_vest = img[120:170, 60:80] # 작업자의 조끼 부분
    hsv_vest = hsv[120:170, 60:80]
print(name)
print(" B G R 평균:", bgr_vest.mean(axis=(0, 1)).round())
print(" H S V 평균:", hsv_vest.mean(axis=(0, 1)).round())
print("HSV 배열:", hsv.shape, hsv.dtype)