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
_output = _data / "evidence" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

# ④. 탐지좌표복원과위험구역판정
# 목표: 가로 640 화면에서 나온 AI 탐지 좌표를 원본 좌표로 복원하고, 작업자의 발 위치로 위험구역 침범을 판정한다

# 문제
# 사용할 것 - 딕셔너리 리스트, for문, if, continue
# 배율 나누기, 
# round, max / min (x, y, w, h) -> (x1, y1, x2, y2) 슬라이싱, 
# cv2.imwrite, os.makedirs

# 할 일
# ① 신뢰도 0.5 미만과 사람이 아닌 탐지는 이유와 함께 제외
# ② 640 화면 박스를 끝 좌표로 바꾸고 원본 (320) 좌표로 복원
# ③ 화면 밖 좌표는 가장자리에 맞춰 원본에서 자르고 evidence 폴더에 저장
# ④ 발 위치 㚍 박스 아래쪽 가운데, 위험구역 안이면 침범, 아니면 정상
# ⑤ 침범 인원과 조치할 내용을 관리자에게 한 줄로 보고


# 출력예
# img = cv2.imread(image_path("cctv_day.png")) # 원본 320×240
# DETECT_W = 640
# danger = (180, 130, 310, 225) # 원본 기준 위험구역
# detections = [{"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},
#             {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},   
#             {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},  
#             {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},         
#             {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)}]   
# # ── 출력 예 ──
# 탐지 1: (60, 106, 82, 200) 발 (71, 200) 정상
# 탐지 2: (190, 148, 208, 216) 발 (199, 216) 침범
# 탐지 3 제외: 사람 아님 (설비)
# 탐지 4 제외: 신뢰도 낮음 (0.41)
# 탐지 5: (300, 180, 320, 240) 발 (310, 240) 정상
# [관리자 보고] 위험구역 안 작업자 1명. 설비 정지 상태와 출입 승인 여부를 확인하세요.

import os                                                        # 증거 이미지를 저장할 폴더를 만들 때 사용한다
import cv2                                                       # 이미지 읽기와 저장에 사용할 OpenCV를 불러온다

img = cv2.imread(image_path("cctv_day.png"))                             # 원본 CCTV 이미지를 읽는다
if img is None:                                                  # 이미지 읽기에 실패했는지 확인한다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 이미지가 없으면 오류를 알린다

DETECT_W = 640                                                   # AI 탐지 화면의 가로 크기를 지정한다
height, width = img.shape[:2]                                     # 원본 이미지의 높이와 너비를 구한다
scale = DETECT_W / width                                         # 원본에서 탐지 화면으로 확대했던 배율을 구한다
danger = (180, 130, 310, 225)                                     # 원본 기준 위험구역의 시작과 끝 좌표다
detections = [                                                   # 탐지 결과를 딕셔너리 리스트에 담는다
    {"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},   # 첫 번째 작업자의 탐지 정보다
    {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},   # 두 번째 작업자의 탐지 정보다
    {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},  # 사람이 아닌 설비의 탐지 정보다
    {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},    # 신뢰도가 낮은 작업자의 탐지 정보다
    {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)},   # 화면 밖으로 일부 벗어난 작업자의 탐지 정보다
]
intrusion_count = 0                                              # 위험구역 침범 인원을 저장한다

for i, detection in enumerate(detections, start=1):               # 탐지 번호를 1부터 붙여 하나씩 처리한다
    if detection["score"] < 0.5:                                 # 신뢰도가 0.5 미만인지 확인한다
        print(f"탐지 {i} 제외: 신뢰도 낮음 ({detection['score']})")  # 신뢰도 때문에 제외한 이유를 출력한다
        continue                                                 # 다음 탐지 결과로 넘어간다
    if detection["label"] != "사람":                             # 사람이 아닌 대상인지 확인한다
        print(f"탐지 {i} 제외: 사람 아님 ({detection['label']})")    # 사람이 아니어서 제외한 이유를 출력한다
        continue                                                 # 다음 탐지 결과로 넘어간다

    x, y, w, h = detection["box"]                                # 시작 좌표와 박스의 너비, 높이를 꺼낸다
    x1 = max(0, min(width, round(x / scale)))                      # 왼쪽 좌표를 원본으로 복원하고 경계 안으로 제한한다
    y1 = max(0, min(height, round(y / scale)))                     # 위쪽 좌표를 원본으로 복원하고 경계 안으로 제한한다
    x2 = max(0, min(width, round((x + w) / scale)))                # 오른쪽 끝 좌표를 원본으로 복원하고 경계로 제한한다
    y2 = max(0, min(height, round((y + h) / scale)))               # 아래쪽 끝 좌표를 원본으로 복원하고 경계로 제한한다
    if x1 >= x2 or y1 >= y2:                                     # 잘라낼 영역이 없는 박스인지 확인한다
        print(f"탐지 {i} 제외: 화면 안에 유효한 박스 없음")          # 빈 영역을 제외한 이유를 출력한다
        continue                                                 # 빈 이미지 저장을 피하고 다음 탐지로 넘어간다

    crop = img[y1:y2, x1:x2]                                     # 세로, 가로 순서로 원본에서 작업자 영역을 자른다
    save_path = str(_output / f"person_{i}.png")                        # 탐지 번호로 저장 파일 이름을 정한다
    if not cv2.imwrite(save_path, crop):                         # 자른 이미지를 저장하고 성공 여부를 확인한다
        raise OSError(f"{save_path} 저장에 실패했습니다.")        # 저장 실패 시 오류를 알린다

    foot = (round((x1 + x2) / 2), y2)                             # 박스 아래쪽 가운데를 발 위치로 정한다
    if danger[0] <= foot[0] <= danger[2] and danger[1] <= foot[1] <= danger[3]:  # 발이 위험구역 안인지 판정한다
        status = "침범"                                         # 위험구역 안이면 침범으로 표시한다
        intrusion_count += 1                                    # 침범 인원을 한 명 늘린다
    else:                                                       # 위험구역 밖에 있는 경우다
        status = "정상"                                         # 위험구역 밖이면 정상으로 표시한다
    print(f"탐지 {i}: {(x1, y1, x2, y2)} 발 {foot} {status}")      # 복원 좌표와 발 위치, 판정 결과를 출력한다

print(f"[관리자 보고] 위험구역 안 작업자 {intrusion_count}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")  # 인원과 조치 내용을 한 줄로 보고한다
