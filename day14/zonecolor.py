from pathlib import Path                                      # 실행 위치와 무관하게 사진 경로를 찾는다.
import numpy as np                                            # 숫자 배열을 만든다.
import cv2                                                    # 색상 변환과 마스크 연산을 한다.

here = Path(__file__).resolve().parent                        # 이 코드가 있는 폴더를 찾는다.
path = here / "data" / "cctv_day.png"                         # 실습 ZIP 안의 사진을 먼저 찾는다.
if not path.is_file():                                        # Cursor 수업 폴더에서 실행했다면
    path = here.parent.parent / "data" / "cctv_day.png"        # 공용 data에서 읽는다.
img = cv2.imread(str(path))                                   # 주간 사진을 BGR로 읽는다.
if img is None:                                               # 읽기 실패를 확인한다.
    raise FileNotFoundError(path)                             # 확인할 경로를 알려준다.
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                    # 색상, 채도, 밝기로 바꾼다.
vest = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 조끼 색이면 255로 표시한다.

zone = np.zeros(img.shape[:2], dtype=np.uint8)               # 사진과 같은 크기의 검은 마스크를 만든다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 구역 꼭짓점을 순서대로 적는다.
polygon = np.array(points, dtype=np.int32)                    # 좌표를 정수 배열로 만든다.
cv2.fillPoly(zone, [polygon], 255)                            # 다각형 내부와 경계를 흰색으로 채운다.

both = cv2.bitwise_and(vest, zone)                            # 두 마스크에서 모두 흰 곳만 남긴다.
in_count = cv2.countNonZero(both)                             # 구역 안의 조끼 색 픽셀 수를 센다.
area = cv2.countNonZero(zone)                                 # 다각형 전체의 픽셀 수를 센다.
if not area:                                                  # 구역이 비어 있으면 나눌 수 없다.
    raise ValueError("구역 좌표를 확인하세요.")                 # 좌표를 다시 확인하도록 알린다.
print("화면 전체 조끼 색:", cv2.countNonZero(vest))             # 사진 전체의 조끼 색 수를 출력한다.
print("구역 안 조끼 색:", in_count)                            # 구역과 겹치는 조끼 색 수를 출력한다.
print("구역 안 비율:", round(in_count / area * 100, 1), "%")   # 구역 넓이를 기준으로 백분율을 계산한다.
mean = cv2.mean(hsv, mask=zone)[:3]                            # 구역 전체의 H, S, V 평균을 구한다.
print("구역 안 평균 색(H, S, V):", [round(v) for v in mean])    # 각 평균을 정수로 반올림한다.

result = cv2.bitwise_and(img, img, mask=both)                  # 겹치는 곳에 원본 색을 남긴다.
cards = []                                                    # 비교할 네 칸을 모은다.
for title, picture in [("vest", vest), ("zone", zone), ("both", both), ("result", result)]:  # 순서대로 저장한다.
    if not cv2.imwrite(str(here / f"{title}.png"), picture):   # 각 단계의 그림을 저장한다.
        raise OSError(title)                                  # 실패한 단계 이름을 알린다.
    if picture.ndim == 2:                                     # 흑백 마스크라면
        picture = cv2.cvtColor(picture, cv2.COLOR_GRAY2BGR)    # 가로로 붙이기 위해 채널 수를 맞춘다.
    card = cv2.copyMakeBorder(picture, 44, 8, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))  # 제목 여백을 둔다.
    label = {"vest": f"Vest color   {cv2.countNonZero(vest):,}", "zone": f"Zone   {area:,}", "both": f"AND   {in_count:,}", "result": f"Inside   {in_count/area:.1%}"}  # 실제 값으로 제목을 만든다.
    cv2.putText(card, label[title], (8, 30), 0, 0.72, (62, 66, 18), 2, cv2.LINE_AA)  # 제목을 적는다.
    cards.append(card)                                        # 한 칸을 추가한다.
if not cv2.imwrite(str(here / "comparison.png"), np.hstack(cards)):  # 네 칸을 가로로 붙여 저장한다.
    raise OSError("comparison.png")                            # 저장 실패를 알린다.
