import numpy as np
import cv2
img = cv2.imread("data/cctv_day.png")
view = img.copy() # 원본은 남겨 둔다
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
polygon = np.array(points, dtype=np.int32)

cv2.polylines(view, [polygon], True, (0, 0, 255), 2) # 다각형 선 (빨강, 두께 2)
# (그림 , [다각형], 닫을지말지 , 색 , 두께)
for x, y in points:
    cv2.circle(view, (x, y), 4, (0, 255, 255), -1) # 꼭짓점 점 (노랑, 채움) 
    # 중심(x,y) , 반지름 4  , 색 , 채움   // 0,255,255 은 노랑

cv2.rectangle(view, (58, 106), (82, 200), (0, 255, 0), 1) # 작업자 박스 (초록)
print("원본 그대로인가:", (img == cv2.imread("data/cctv_day.png")).all())
print("그린 선의 픽셀:", view[130, 250], "/ 원본:", img[130, 250])
cv2.imwrite("zone_lines.png", view)