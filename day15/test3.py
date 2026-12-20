# 임계값을 바꿔 가며 기록하기
# 낮으면 벽과 바닥까지 잡히고 높으면 안전모를 놓친다 표로 남기면 적당한 구간이 보인다
# THRESHOLDTEST.PY
import cv2
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
gray = cv2.medianBlur(gray, 5)
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)] # 안전모 두 개 (x1, y1, x2, y2)
print("임계값 | 안전모 (288칸) | 그 밖")
for t in [80, 120, 160, 200, 250]:
    _, binary = cv2.threshold(gray, t, 255, cv2.THRESH_BINARY)
    found = 0
    for x1, y1, x2, y2 in helmets:
        found += cv2.countNonZero(binary[y1:y2, x1:x2])
    other = cv2.countNonZero(binary) - found
    print(f"{t:6} | {found:14} | {other}")