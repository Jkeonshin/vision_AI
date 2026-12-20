# OTSU.PY 자동으로 임계값을 찾아준다
import cv2
for name in ["day", "night"]:
    gray = cv2.imread(f"data/cctv_{name}.png", cv2.IMREAD_GRAYSCALE)
    _, fixed = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)
    t, auto = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    print(name)
    print(" 고정 200 → 밝은 픽셀", cv2.countNonZero(fixed))
    print(" 자동", t, "→ 밝은 픽셀", cv2.countNonZero(auto))
    print(" 벽 부분이 잡혔나:", auto[30, 100] == 255)