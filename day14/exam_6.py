# 목표: 탐지 박스마다 조끼 색 비율을 계산해 확인 상태를 나누고, 색만으로 착용을 확정할 수 없는 사례를 찾는다
# 문제
# 사용할 것
# cv2.inRange, 슬라이싱, cv2.countNonZero
# 리스트 안 딕셔너리, if / elif / else
# def, f string, 비율 계산

# 할 일
# ① 박스 안에서 세로 10%~70% 부분만 잘라 조끼 색 비율 계산
# ② 비율 60 이상 조끼 색 있음, 20 이상 재확인, 미만 조끼 색 없음
# ③ 박스마다 종류, 비율, 판정 출력
# ④ 종류가 사람이 아닌데 조끼 색 있음 인 박스에 색이 비슷한 물체 표시
# ⑤ 색상만으로 조끼 착용을 확정할 수 없는 이유를 보고 문장으로 출력

# # ── 출력 예──
# day
# 사람 80% 조끼 색 있음
# 사람 76% 조끼 색 있음
# 설비 0% 조끼 색 없음
# orange
# 사람 80% 조끼 색 있음
# 설비 덮개 100% 조끼 색 있음 ← 색이 비슷한 물체
# [관리자 보고] 설비 덮개도 조끼와 같은 색으로 잡힙니다. 색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다.
# 풀이: 탐지 박스별 조끼 색 비율 계산과 판정

from pathlib import Path                                               # 실행 파일 기준으로 이미지 경로를 찾는다.

import numpy as np                                                      # HSV 범위를 배열로 만든다.
import cv2                                                              # 이미지를 읽고 조끼 색 픽셀을 찾는다.

# 주어진 데이터 : 박스 (x, y, 가로, 세로)
data_dir = Path(__file__).resolve().parents[2] / "data"                  # workspace의 data 폴더를 찾는다.
photos = {
    "day": cv2.imread(str(data_dir / "cctv_day.png")),                    # 주간 CCTV 사진을 읽는다.
    "orange": cv2.imread(str(data_dir / "cctv_orange.png")),              # 주황색 설비 덮개가 있는 사진을 읽는다.
}
targets = {"day": [{"label": "사람", "box": (60, 106, 22, 94)},
                   {"label": "사람", "box": (190, 148, 18, 69)},
                   {"label": "설비", "box": (235, 145, 60, 55)}],
           "orange": [{"label": "사람", "box": (60, 106, 22, 94)},
                      {"label": "설비 덮개", "box": (245, 163, 40, 28)}]}


lower = np.array([5, 120, 120], dtype=np.uint8)                           # 조끼 색으로 인정할 HSV 최솟값을 정한다.
upper = np.array([20, 255, 255], dtype=np.uint8)                          # 조끼 색으로 인정할 HSV 최댓값을 정한다.


def vest_color_ratio(mask, box):                                        # 박스의 세로 10~70% 구간에서 색 비율을 구한다.
    x, y, width, height = box                                           # 박스 좌표와 가로·세로 길이를 꺼낸다.
    top = y + round(height * 0.10)                                      # 높이의 10%를 가장 가까운 픽셀로 맞춘다.
    bottom = y + round(height * 0.70)                                   # 높이의 70%를 슬라이스 끝으로 정한다.
    region = mask[top:bottom, x:x + width]                              # 박스의 가로 범위와 세로 구간을 잘라낸다.
    matches = cv2.countNonZero(region)                                  # 잘라낸 영역에서 조끼 색 픽셀을 센다.
    return matches / region.size * 100                                  # 전체 영역에서 조끼 색이 차지하는 백분율을 구한다.


for name, detections in targets.items():                               # 사진별로 주어진 탐지 결과를 확인한다.
    photo = photos[name]                                                # 같은 이름의 사진을 가져온다.
    if photo is None:                                                   # 사진 읽기에 실패했는지 확인한다.
        raise FileNotFoundError(f"cctv_{name}.png 파일을 읽을 수 없습니다.")
    hsv = cv2.cvtColor(photo, cv2.COLOR_BGR2HSV)                         # BGR 이미지를 HSV로 변환한다.
    mask = cv2.inRange(hsv, lower, upper)                                # 조끼 색 범위에 든 픽셀만 표시한다.
    print(name)                                                         # 사진 이름을 먼저 출력한다.

    for detection in detections:                                        # 사진 안의 박스를 하나씩 확인한다.
        label = detection["label"]                                      # 박스의 종류를 가져온다.
        ratio = vest_color_ratio(mask, detection["box"])                # 해당 박스의 조끼 색 비율을 계산한다.
        if ratio >= 60:                                                 # 60% 이상이면 조끼 색이 있다고 판정한다.
            status = "조끼 색 있음"                                     # 기본 판정 문구를 정한다.
            if label != "사람":                                         # 사람이 아닌 대상인지 확인한다.
                status += " ← 색이 비슷한 물체"                        # 비슷한 색을 띠는 물체임을 표시한다.
        elif ratio >= 20:                                               # 20% 이상 60% 미만인 경우다.
            status = "재확인"                                           # 사람이 다시 확인할 대상으로 표시한다.
        else:                                                           # 20% 미만인 경우다.
            status = "조끼 색 없음"                                     # 조끼 색이 없다고 표시한다.
        print(f"{label} {ratio:.0f}% {status}")                           # 종류, 정수로 표시한 비율, 판정을 출력한다.

print(                                                                  # 색만으로 착용을 확정할 수 없는 이유를 보고한다.
    "[관리자 보고] 설비 덮개도 조끼와 같은 색으로 잡힙니다. "
    "색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다."
)
