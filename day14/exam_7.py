# ③. 구역 안내도 만들기
# 목표: 구역 3곳을 서로 다른 색으로 한 화면에 표시하고, 번호와 범례를 넣은 구역 안내도를 만든다


# 사용할 것
# cv2.fillPoly, cv2.addWeighted, cv2.polylines
# cv2.circle, cv2.rectangle, cv2.putText
# np.full, np.vstack, enumerate, 딕셔너리 리스트
# 할 일
# ① 사본에 구역 3곳을 각각의 색으로 채우고 원본과 한 번만 섞기 (구역 색 35%)
# ② 구역마다 경계선과 번호1, 2, 3를 그리기
# ③ 번호 위치는 꼭짓점 좌표의 평균으로 계산
# ④ 화면 아래에 높이 60의 흰 범례를 붙여 색 칸, 번호, 영문 이름 쓰기
# ⑤ zonemap.png로 저장하고 크기와 구역별 넓이 출력




# # ── 출력 예──
# 1 DANGER 번호 위치 (254, 172) 넓이 12366
# 2 PATH 번호 위치 (85, 154) 넓이 17613
# 3 WINDOW 번호 위치 (265, 30) 넓이 2911
# 안내도: (240, 320, 3) → (300, 320, 3)

from pathlib import Path                                               # 실행 파일을 기준으로 이미지 경로를 찾는다.

import cv2                                                              # 이미지 읽기, 그리기, 저장에 사용한다.
import numpy as np                                                       # 좌표 배열과 범례 이미지를 만든다.

# 주어진 데이터
workspace = Path(__file__).resolve().parents[2]                          # workspace 폴더를 찾는다.
image_path = workspace / "data" / "cctv_day.png"                         # 주간 CCTV 사진의 경로를 정한다.
img = cv2.imread(str(image_path))                                       # CCTV 원본을 읽는다.
zones = [                                                               # 구역마다 이름, BGR 색, 꼭짓점을 저장한다.
    {"name": "DANGER", "color": (0, 0, 255),
     "points": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]},
    {"name": "PATH", "color": (0, 160, 0),
     "points": [[0, 103], [170, 103], [170, 205], [0, 205]]},
    {"name": "WINDOW", "color": (200, 100, 0),
     "points": [[230, 10], [300, 10], [300, 50], [230, 50]]},
]

if img is None:                                                         # 원본을 읽지 못했는지 확인한다.
    raise FileNotFoundError(f"이미지를 읽을 수 없습니다. {image_path}")     # 읽지 못한 경로를 알린다.

height, width = img.shape[:2]                                            # 원본의 높이와 너비를 가져온다.
overlay = img.copy()                                                     # 구역 색을 칠할 사본을 만든다.
polygons = [np.array(zone["points"], dtype=np.int32) for zone in zones]    # 꼭짓점을 OpenCV가 쓰는 정수 배열로 바꾼다.
for zone, polygon in zip(zones, polygons):                                # 구역과 꼭짓점 배열을 하나씩 가져온다.
    cv2.fillPoly(overlay, [polygon], zone["color"])                       # 사본 위에 현재 구역을 채운다.

view = cv2.addWeighted(img, 0.65, overlay, 0.35, 0)                       # 세 구역을 채운 뒤 원본과 한 번만 섞는다.
legend = np.full((60, width, 3), 255, dtype=np.uint8)                     # 높이 60인 흰색 범례를 만든다.
font = cv2.FONT_HERSHEY_SIMPLEX                                           # 번호와 범례에 쓸 글꼴을 정한다.

for number, (zone, polygon) in enumerate(zip(zones, polygons), start=1):  # 구역에 1번부터 번호를 붙인다.
    name, color = zone["name"], zone["color"]                             # 현재 구역의 이름과 색을 가져온다.
    x, y = map(int, polygon.mean(axis=0))                                # 꼭짓점의 x, y 평균으로 번호 위치를 구한다.
    cv2.polylines(view, [polygon], True, color, 2, cv2.LINE_AA)           # 다각형을 닫아 구역 경계선을 그린다.
    cv2.circle(view, (x, y), 11, color, -1, cv2.LINE_AA)                  # 번호가 잘 보이도록 배경 원을 그린다.
    text = str(number)                                                   # 번호를 그릴 문자열로 바꾼다.
    (text_width, text_height), _ = cv2.getTextSize(text, font, 0.5, 1)     # 번호의 글자 크기를 구한다.
    origin = (x - text_width // 2, y + text_height // 2)                   # 글자를 원의 중심에 맞춘다.
    cv2.putText(view, text, origin, font, 0.5, (255, 255, 255), 1, cv2.LINE_AA)  # 원 안에 흰 번호를 쓴다.

    mask = np.zeros((height, width), dtype=np.uint8)                      # 구역 넓이를 셀 검은 마스크를 만든다.
    cv2.fillPoly(mask, [polygon], 255)                                    # 현재 구역의 픽셀을 흰색으로 채운다.
    area = cv2.countNonZero(mask)                                        # 채워진 픽셀 수를 넓이로 계산한다.
    print(f"{number} {name} 번호 위치 ({x}, {y}) 넓이 {area}")              # 번호 위치와 구역 넓이를 출력한다.

    left = (number - 1) * width // len(zones) + 8                        # 범례를 구역 수만큼 나눠 칸의 시작점을 구한다.
    cv2.rectangle(legend, (left, 22), (left + 15, 37), color, -1)         # 구역과 같은 색으로 네모를 그린다.
    label = f"{number} {name}"                                            # 범례에 표시할 번호와 영문 이름을 합친다.
    cv2.putText(legend, label, (left + 22, 35), font, 0.42, (0, 0, 0), 1, cv2.LINE_AA)  # 색 칸 옆에 범례 이름을 쓴다.

zone_map = np.vstack((view, legend))                                     # 안내도 아래에 흰색 범례를 붙인다.
output_path = workspace / "zonemap.png"                                 # workspace에 저장할 파일 경로를 정한다.
if not cv2.imwrite(str(output_path), zone_map):                          # 안내도를 저장하고 성공 여부를 확인한다.
    raise OSError(f"이미지를 저장할 수 없습니다. {output_path}")           # 저장에 실패한 경로를 알린다.
print(f"안내도: {img.shape} → {zone_map.shape}")                           # 원본과 완성된 안내도의 크기를 출력한다.
