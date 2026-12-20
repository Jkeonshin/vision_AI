import cv2


gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE) # 흰 점·검은 점이 섞인 사진
gauss = cv2.GaussianBlur(gray, (5, 5), 0) # 가까운 픽셀에 무게를 더 준 평균
median = cv2.medianBlur(gray, 5) # 5×5 칸을 줄 세워 가운데 값
for name, img in [("원본", gray), ("가우시안", gauss), ("중앙값", median)]:
    floor = img[215:235, 20:150] # 아무것도 없는 바닥
    print(f"{name}: 바닥 최소 {floor.min()} 최대 {floor.max()} 표준편차 {floor.std():.1f}")

part = gray[210:215, 30:35] 
print(part)

# 흰 점이 가운데 있는 5×5 칸
print("평균:", round(part.mean(), 1), "/ 가운데 값:", median[212, 32])