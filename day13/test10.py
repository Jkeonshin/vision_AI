# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 실행 위치와 관계없이 workspace/data를 찾는다.
_data = _file.parents[2] / "data"
if not _data.is_dir():  # work만 따로 복사한 경우
    _data = _file.parents[1] / "data"

def image_path(name):
    path = _data / name
    if not path.is_file():
        path = _file.parents[1] / "inputs" / name
    return str(path)


# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "zones" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

# ③. 구역확대시트만들기
# 목표: 설정된 구역 3곳을 잘라 높이를 맞추고 가로로 이어 붙여, 관제 화면용 확대 시트 한 장을 만든다

# 문제
# 사용할 것
# 슬라이싱, 딕셔너리 반복, enumerate
# cv2.resize, 배율 계산, round
# np.full, np.hstack 
# cv2.imwrite

# 할 일
# ① 구역 3곳을 차례로 자르기
# ② 높이를 모두 160으로 맞추고 가로는 같은 배율로 바꾸기
# ③ 조각 사이에 폭 6의 흰 구분선을 넣어 가로로 이어 붙이기
# ④ zone_sheet.png로 저장하고 조각별 크기 변화 출력
# ⑤ 시트의 가로 = 조각 가로 합 + 구분선 합인지 확인

# img = cv2.imread(image_path("cctv_day.png"))
# zones = {"위험구역": (180, 130, 310, 225), "통로": (0, 103, 170, 205), "창문": (230, 10, 300, 50)}
# H = 160 # 맞출 높이
# # ── 출력 예 ──
# 위험구역 (95, 130, 3) → (160, 219, 3)
# 통로 (102, 170, 3) → (160, 267, 3)
# 창문 (40, 70, 3) → (160, 280, 3)
# 시트: (160, 778, 3)
# 가로 길이 확인: True

import cv2                                                       # 이미지 읽기, 크기 변경, 저장에 사용할 OpenCV를 불러온다
import numpy as np                                               # 흰 구분선 생성과 이미지 연결에 사용할 NumPy를 불러온다

img = cv2.imread(image_path("cctv_day.png"))                             # 원본 CCTV 이미지를 읽는다
if img is None:                                                  # 이미지를 정상적으로 읽었는지 확인한다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 파일이 없으면 경로 확인을 안내한다

zones = {                                                        # 구역 이름과 (x1, y1, x2, y2) 좌표를 저장한다
    "위험구역": (180, 130, 310, 225),                             # 위험구역의 좌상단과 우하단 좌표다
    "통로": (0, 103, 170, 205),                                  # 통로의 좌상단과 우하단 좌표다
    "창문": (230, 10, 300, 50),                                  # 창문의 좌상단과 우하단 좌표다
}
H = 160                                                          # 모든 조각의 높이를 160픽셀로 맞춘다
gap = 6                                                          # 조각 사이 구분선의 너비를 6픽셀로 정한다
divider = np.full((H, gap, 3), 255, dtype=img.dtype)               # 원본과 같은 자료형으로 흰색 구분선을 만든다
parts = []                                                       # 조각과 구분선을 연결 순서대로 담을 리스트다
width_sum = 0                                                    # 크기를 바꾼 조각들의 너비 합계를 저장한다

for i, (name, box) in enumerate(zones.items()):                   # 딕셔너리 순서대로 번호와 구역 정보를 꺼낸다
    x1, y1, x2, y2 = box                                        # 구역 좌표를 각각의 변수에 담는다
    crop = img[y1:y2, x1:x2]                                     # 세로, 가로 순서로 슬라이싱하여 구역을 자른다
    h, w = crop.shape[:2]                                        # 자른 구역의 높이와 너비를 구한다
    scale = H / h                                                # 원래 높이를 목표 높이로 바꾸는 배율을 계산한다
    new_w = round(w * scale)                                     # 같은 배율을 가로에 적용하고 정수로 반올림한다
    resized = cv2.resize(crop, (new_w, H))                        # (너비, 높이) 순서로 크기를 지정해 확대한다
    if i > 0:                                                   # 첫 번째 조각을 제외한 나머지 조각 앞에만 구분선을 넣는다
        parts.append(divider)                                   # 조각 사이에 흰색 구분선을 추가한다
    parts.append(resized)                                       # 확대된 조각을 연결 목록에 추가한다
    width_sum += new_w                                          # 확대된 조각의 너비를 합계에 더한다
    print(f"{name} {crop.shape} → {resized.shape}")              # 구역별 크기 변경 전후를 출력한다

sheet = np.hstack(parts)                                         # 조각과 구분선을 가로로 이어 붙여 시트를 만든다
if not cv2.imwrite(str(_output / "zone_sheet.png"), sheet):                     # 완성된 시트를 저장하고 저장 성공 여부를 확인한다
    raise OSError("zone_sheet.png 저장에 실패했습니다.")         # 저장에 실패하면 오류를 알린다
print(f"시트: {sheet.shape}")                                   # 완성된 시트의 높이, 너비, 채널 수를 출력한다
print(f"가로 길이 확인: {sheet.shape[1] == width_sum + gap * (len(zones) - 1)}")  # 조각 너비 합과 구분선 너비 합을 검증한다
