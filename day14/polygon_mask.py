from pathlib import Path                                      # 실행 위치와 관계없이 경로를 찾는다.
import sys                                                    # 화면 없이 저장하는 옵션을 확인한다.
import numpy as np                                            # 꼭짓점과 마스크를 배열로 만든다.
import cv2                                                    # 사진을 읽고 다각형을 그린다.

here = Path(__file__).resolve().parent                        # 코드 파일이 있는 폴더를 찾는다.
data = here / "data"                                          # 압축을 푼 폴더 안의 data를 먼저 확인한다.
if not (data / "cctv_day.png").is_file():                     # 수업 프로젝트에서 실행하는 경우
    data = here.parent.parent / "data"                         # 공용 data 폴더를 사용한다.
img = cv2.imread(str(data / "cctv_day.png"))                   # 주간 사진을 읽는다.
if img is None:                                               # 사진을 못 읽었으면
    raise FileNotFoundError(data / "cctv_day.png")             # 확인할 경로를 알려준다.
h, w = img.shape[:2]                                          # 사진의 세로와 가로를 구한다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # (x, y) 다섯 점을 순서대로 적는다.
polygon = np.array(points, dtype=np.int32)                    # 좌표 목록을 32비트 정수 배열로 바꾼다.
zone = np.zeros((h, w), dtype=np.uint8)                       # 사진과 같은 크기의 검은 흑백 마스크를 만든다.
cv2.fillPoly(zone, [polygon], 255)                            # 다각형 경계와 안쪽을 흰색으로 채운다.

print("배열 모양:", polygon.shape)                             # 꼭짓점 5개에 각각 좌표 2개가 있다.
print("구역 안 (250, 150):", zone[150, 250])                   # 배열은 세로 y, 가로 x 순서로 읽는다.
print("잘린 모서리 (307, 133):", zone[133, 307])               # 대각선 바깥의 점은 검은색이다.
print("구역 넓이:", cv2.countNonZero(zone), "픽셀")           # 값이 0이 아닌 픽셀을 센다.
inside = cv2.bitwise_and(img, img, mask=zone)                 # 흰색 위치의 원본 색만 남긴다.
outline = img.copy()                                          # 경계선을 그릴 사본을 만든다.
cv2.polylines(outline, [polygon], True, (0, 0, 255), 2)       # 마지막 점을 첫 점에 연결해 빨간 선을 그린다.
mask_bgr = cv2.cvtColor(zone, cv2.COLOR_GRAY2BGR)             # 사진과 나란히 놓기 위해 마스크를 3채널로 바꾼다.
panels = []                                                   # 제목을 붙인 세 칸을 모은다.
for title, picture in [("original + polygon", outline), ("zone mask", mask_bgr), ("inside only", inside)]:  # 처리 순서대로 꺼낸다.
    card = cv2.copyMakeBorder(picture, 54, 12, 9, 9, cv2.BORDER_CONSTANT, value=(255, 255, 255))  # 제목 여백을 둔다.
    cv2.putText(card, title, (9, 23), 0, 0.56, (20, 20, 20), 1, cv2.LINE_AA)  # 각 단계의 이름을 적는다.
    cv2.putText(card, f"{w}x{h}", (9, 44), 0, 0.44, (92, 92, 92), 1, cv2.LINE_AA)  # 해상도를 적는다.
    panels.append(card)                                       # 완성한 칸을 추가한다.
view = np.hstack(panels)                                      # 세 칸을 가로로 합친다.
for name, picture in [("zone_only", inside), ("zone_mask", zone), ("outline", outline), ("comparison", view)]:  # 저장할 그림을 순회한다.
    if not cv2.imwrite(str(here / f"{name}.png"), picture):    # 코드 옆에 각 그림을 저장한다.
        raise OSError(f"{name}.png 저장 실패")                 # 저장 실패를 알린다.
if "--save-only" not in sys.argv:                             # 화면 표시가 필요할 때만 창을 연다.
    cv2.imshow("Polygon mask", view)                           # 세 단계의 결과를 함께 보여준다.
    cv2.waitKey(0)                                             # 키를 누를 때까지 기다린다.
    cv2.destroyAllWindows()                                    # 화면을 닫는다.
