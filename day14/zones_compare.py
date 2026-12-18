from pathlib import Path  # 현재 파일을 기준으로 경로를 찾는다.
import numpy as np  # 좌표와 마스크를 배열로 만든다.
import cv2  # 사진을 읽고 마스크를 처리한다.

# 주어진 데이터
here = Path(__file__).resolve().parent  # 실습 코드가 있는 폴더를 찾는다.
data = here / "data"  # 압축 파일 안의 사진을 먼저 확인한다.
if not (data / "cctv_day.png").is_file():  # Cursor로 실행하는 경우
    data = here.parent.parent / "data"  # 수업 공용 폴더에서 읽는다.
img = cv2.imread(str(data / "cctv_day.png"))  # 주간 사진을 불러온다.
zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],  # 위험구역의 다섯 점
         "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}  # 통로의 네 점


def zone_mask(img, points):                                           # 꼭짓점으로 구역 마스크를 만드는 함수다.
    polygon = np.array(points, dtype=np.int32)                         # 꼭짓점 좌표를 OpenCV가 받는 정수 배열로 바꾼다.
    mask = np.zeros(img.shape[:2], dtype=np.uint8)                     # 원본과 높이와 너비가 같은 검은 마스크를 만든다.
    cv2.fillPoly(mask, [polygon], 255)                                 # 다각형 안쪽과 경계의 픽셀을 255로 채운다.
    return mask                                                       # 완성한 구역 마스크를 돌려준다.


if img is None:                                                       # 원본 사진이 정상적으로 읽혔는지 확인한다.
    raise FileNotFoundError(data / "cctv_day.png")  # 읽지 못한 파일 경로를 알려준다.

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                             # 원본 사진을 BGR에서 HSV로 변환한다.
lower = np.array([5, 120, 120], dtype=np.uint8)                         # 조끼 색으로 판단할 HSV 최솟값을 정한다.
upper = np.array([20, 255, 255], dtype=np.uint8)                       # 조끼 색으로 판단할 HSV 최댓값을 정한다.
vest_mask = cv2.inRange(hsv, lower, upper)                            # 조끼 색 범위에 들어오는 픽셀을 255로 표시한다.

all_zones = np.zeros(img.shape[:2], dtype=np.uint8)                    # 두 구역을 합칠 검은 마스크를 만든다.
for name, points in zones.items():                                    # 위험구역과 통로를 차례로 확인한다.
    mask = zone_mask(img, points)                                     # 현재 구역의 다각형 마스크를 만든다.
    area = cv2.countNonZero(mask)                                     # 현재 구역의 전체 픽셀 수를 센다.
    vest_in_zone = cv2.bitwise_and(vest_mask, mask)                    # 두 마스크가 모두 255인 픽셀만 남긴다.
    count = cv2.countNonZero(vest_in_zone)                            # 현재 구역 안의 조끼 색 픽셀 수를 센다.
    if not area:  # 화면에 구역이 없으면 0으로 나눌 수 없다.
        raise ValueError(f"{name} 좌표를 확인하세요.")  # 확인할 구역을 알려준다.
    ratio = count / area                                             # 현재 구역 전체에서 조끼 색이 차지하는 비율을 구한다.
    print(f"{name} 넓이 {area} 조끼 색 {count} ({ratio:.1%})")           # 구역별 넓이와 검출 결과를 출력한다.
    all_zones = cv2.bitwise_or(all_zones, mask)                        # 현재 구역을 합친 마스크에 추가한다.

outside_zones = cv2.bitwise_not(all_zones)                            # 두 구역 모두에 속하지 않는 픽셀을 255로 표시한다.
vest_outside = cv2.bitwise_and(vest_mask, outside_zones)               # 구역 밖에서 검출된 조끼 색만 남긴다.
print(f"구역 밖 조끼 색: {cv2.countNonZero(vest_outside)}")               # 어느 구역에도 속하지 않는 조끼 색 픽셀을 출력한다.

zones_only = cv2.bitwise_and(img, img, mask=all_zones)                 # 두 구역 안의 원본 색을 남기고 바깥은 검게 만든다.
if not cv2.imwrite(str(here / "zones_only.png"), zones_only):                      # 결과를 PNG로 저장하고 성공 여부를 확인한다.
    raise OSError("이미지를 저장할 수 없습니다: zones_only.png")          # 저장에 실패한 파일 이름을 알려준다.

danger = zone_mask(img, zones["위험구역"])  # 오른쪽 다각형을 그린다.
walk = zone_mask(img, zones["통로"])  # 왼쪽 사각형을 그린다.
pictures = [danger, walk, all_zones, outside_zones, vest_outside, zones_only]  # 여섯 단계를 정한다.
titles = ["Danger", "Walkway", "OR", "NOT", "Vest outside", "Zones only"]  # 칸의 제목을 정한다.
cards = []  # 비교 화면에 사용할 사진을 모은다.
for title, picture in zip(titles, pictures):  # 제목과 그림을 함께 꺼낸다.
    if picture.ndim == 2:  # 흑백 마스크라면
        picture = cv2.cvtColor(picture, cv2.COLOR_GRAY2BGR)  # 컬러 사진과 채널 수를 맞춘다.
    card = cv2.copyMakeBorder(picture, 40, 8, 6, 6, cv2.BORDER_CONSTANT, value=(255,255,255))  # 제목 여백을 만든다.
    cv2.putText(card, title, (8, 27), 0, 0.65, (64, 72, 12), 2, cv2.LINE_AA)  # 제목을 표시한다.
    cards.append(card)  # 한 칸을 추가한다.
view = np.vstack([np.hstack(cards[:3]), np.hstack(cards[3:])])  # 2행 3열로 합친다.
if not cv2.imwrite(str(here / "comparison.png"), view):  # 비교 화면을 저장한다.
    raise OSError("comparison.png")  # 저장에 실패한 파일을 알려준다.
