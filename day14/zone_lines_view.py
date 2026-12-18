from pathlib import Path                                      # 파일 위치를 기준으로 경로를 찾는다.
import numpy as np                                            # 꼭짓점을 배열로 바꾼다.
import cv2                                                    # 사진을 읽고 도형을 그린다.

here = Path(__file__).resolve().parent                        # 현재 코드가 있는 폴더다.
path = here / "data" / "cctv_day.png"                         # 압축을 푼 폴더에서 사진을 찾는다.
if not path.is_file():                                        # 수업 프로젝트에서 실행하면
    path = here.parent.parent / "data" / "cctv_day.png"        # 공용 data 폴더를 사용한다.
img = cv2.imread(str(path))                                   # 주간 사진을 BGR로 읽는다.
if img is None:                                               # 사진이 정상적으로 열리지 않으면
    raise FileNotFoundError(path)                             # 확인할 파일 경로를 알린다.
view = img.copy()                                             # 원본과 별도로 그릴 복사본을 만든다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 꼭짓점을 (x, y) 순서로 적는다.
polygon = np.array(points, dtype=np.int32)                    # 꼭짓점을 정수 배열로 바꾼다.

cv2.polylines(view, [polygon], True, (0, 0, 255), 2)          # 마지막 점과 첫 점까지 빨간 선으로 잇는다.
lines = view.copy()                                           # 경계선만 그린 단계를 보관한다.
for x, y in points:                                           # 꼭짓점 다섯 개를 하나씩 꺼낸다.
    cv2.circle(view, (x, y), 4, (0, 255, 255), -1)            # 반지름 4인 노란 원의 안쪽까지 채운다.
corners = view.copy()                                         # 노란 꼭짓점을 추가한 단계를 보관한다.
cv2.rectangle(view, (58, 106), (82, 200), (0, 255, 0), 1)    # 왼쪽 작업자를 초록색 사각형으로 표시한다.

print("원본 그대로인가:", np.array_equal(img, cv2.imread(str(path))))  # 파일에서 다시 읽은 사진과 모든 값을 비교한다.
print("그린 선의 픽셀:", view[130, 250], "/ 원본:", img[130, 250])      # (250, 130)은 배열에서 [130, 250]이다.
cards = []                                                    # 비교 화면에 넣을 사진을 모은다.
for title, picture in [("1  Original", img), ("2  polylines", lines), ("3  circle", corners), ("4  rectangle", view)]:  # 처리 순서대로 읽는다.
    card = cv2.copyMakeBorder(picture, 38, 6, 6, 6, cv2.BORDER_CONSTANT, value=(255,255,255))  # 제목 공간을 둔다.
    cv2.putText(card, title, (8, 26), 0, 0.62, (73, 68, 14), 2, cv2.LINE_AA)  # 단계 이름을 쓴다.
    cards.append(card)                                        # 완성한 한 칸을 모은다.
grid = np.vstack([np.hstack(cards[:2]), np.hstack(cards[2:])])  # 두 장씩 붙여 위아래로 놓는다.
for name, photo in [("zone_lines.png", view), ("comparison.png", grid)]:  # 최종 사진과 비교 화면을 저장한다.
    if not cv2.imwrite(str(here / name), photo):               # 코드 옆에 파일을 저장하고 확인한다.
        raise OSError(name)                                   # 실패한 파일 이름을 알린다.
