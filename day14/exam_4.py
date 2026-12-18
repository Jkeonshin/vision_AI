# 위험구역표시화면만들기
# 목표: 위험구역을 반투명 빨강으로 칠하고 경계선과 이름을 넣어 관제 화면용 이미지로 저장한다
# 21
# 문제
# 사용할 것 img.copy , cv2.fillPoly, cv2.addWeighted · cv2.polylines, cv2.getTextSize · cv2.rectangle㏙채움㏚, cv2.putText, def
# ① draw㏇zone㏙img, points, label, color㏚ 함수 만들기
# ② 구역 안을 색 30㚠, 원본 70㚠로 섞기
# ③ 경계선㏙두께 2㏚과 이름 칸㏙배경 㚉 흰 글자㏚을 구역 왼쪽 위에 그리기
# ④ 원본 사진은 변하지 않았는지 True / False로 확인
# ⑤ 구역 안·밖 픽셀의 변화를 출력하고 zone㏇view.png로 저장

# ■ 문제  위험구역을 반투명 빨강으로 칠하고 경계선과 이름을 넣어 관제 화면용 이미지로 저장한다
#
# ■ 출력 예
#   원본 유지: True
#   구역 안 (225, 180): [ 96 145 150] → [ 67 102 182]
#   구역 밖 (100, 50): [164 164 168] → [164 164 168]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import cv2

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
RED = (0, 0, 255)                    # B, G, R

# 여기에 코드를 작성하세요
def draw_zone(img, points, label, color):                              # 원본을 유지하면서 구역을 표시한 이미지를 만드는 함수다.
    polygon = np.array(points, dtype=np.int32)                          # 꼭짓점 목록을 OpenCV가 받는 정수 배열로 바꾼다.
    overlay = img.copy()                                                # 원본을 직접 칠하지 않도록 복사본을 만든다.
    cv2.fillPoly(overlay, [polygon], color)                             # 복사본에서 다각형 안쪽을 지정한 색으로 채운다.
    result = cv2.addWeighted(overlay, 0.3, img, 0.7, 0)                  # 칠한 색 30%와 원본 70%를 섞는다.
    cv2.polylines(result, [polygon], True, color, 2)                    # 다각형을 닫아 두께 2의 경계선을 그린다.

    font = cv2.FONT_HERSHEY_SIMPLEX                                     # 이름 칸에 사용할 글꼴을 정한다.
    scale, thickness, padding = 0.5, 1, 4                              # 글자 크기와 두께, 배경 안쪽의 여백을 정한다.
    (text_w, text_h), baseline = cv2.getTextSize(label, font, scale, thickness)  # 글자 크기와 글자 기준선 아래 높이를 구한다.
    label_w, label_h = text_w + 2 * padding, text_h + baseline + 2 * padding    # 여백을 포함한 이름 칸의 크기를 구한다.
    x = int(polygon[:, 0].min())                                       # 구역의 가장 왼쪽 x좌표를 구한다.
    y = max(0, int(polygon[:, 1].min()) - label_h)                       # 이름 칸을 구역 위에 놓고 화면 위쪽을 벗어나지 않게 한다.
    cv2.rectangle(result, (x, y), (x + label_w, y + label_h), color, -1) # 이름 칸의 배경을 지정한 색으로 채운다.
    text_pos = (x + padding, y + padding + text_h)                     # 여백과 글자 높이를 반영해 글자를 쓸 위치를 정한다.
    cv2.putText(result, label, text_pos, font, scale, (255, 255, 255), thickness, cv2.LINE_AA)  # 배경 위에 흰 글자로 구역 이름을 쓴다.
    return result                                                     # 구역 표시가 끝난 이미지를 돌려준다.


if img is None:                                                        # 원본 사진이 정상적으로 읽혔는지 확인한다.
    raise FileNotFoundError("이미지를 읽을 수 없습니다: data/cctv_day.png")  # 읽지 못한 사진의 경로를 알려준다.

original = img.copy()                                                  # 원본이 바뀌었는지 검사할 비교용 복사본을 만든다.
zone_view = draw_zone(img, points, "DANGER", RED)                        # 위험구역을 빨간색으로 칠하고 이름을 표시한다.
print(f"원본 유지: {np.array_equal(img, original)}")                      # 복사해 둔 사진과 원본이 같은지 출력한다.

for name, (x, y) in (("안", (225, 180)), ("밖", (100, 50))):              # 문제에서 지정한 안쪽과 바깥쪽 픽셀을 하나씩 확인한다.
    print(f"구역 {name} ({x}, {y}): {original[y, x]} → {zone_view[y, x]}")  # 같은 좌표의 표시 전후 BGR 값을 출력한다.

if not cv2.imwrite("zone_view.png", zone_view):                         # 구역을 표시한 사진을 PNG로 저장하고 성공 여부를 확인한다.
    raise OSError("이미지를 저장할 수 없습니다: zone_view.png")             # 저장에 실패한 파일 이름을 알려준다.
