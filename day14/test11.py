import cv2

img = cv2.imread("data/cctv_day.png")
view = img.copy()
text = "DANGER ZONE" 
font = cv2.FONT_HERSHEY_SIMPLEX
scale, thick = 0.5, 1 
x, y = 180, 126 # 영문으로 쓴다

# 글자의 왼쪽 아래 위치
(tw, th), base = cv2.getTextSize(text, font, scale, thick) 
print("글자 가로", tw, "세로", th, "아래 여백", base)

# 글자 크기 재기
cv2.rectangle(view, (x, y - th - 4), (x + tw, y + base), (0, 0, 255), -1) 
cv2.putText(view, text, (x, y), font, scale, (255, 255, 255), thick)
print("글자 오른쪽 끝:", x + tw, "/ 화면 가로:", img.shape[1])
cv2.imwrite("zone_text.png", view)