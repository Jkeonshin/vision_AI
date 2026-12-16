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



# 문제
# 종합 실습 ①. 점검 지점 좌표 검사기
# 목표: 점검표에 적힌 지점 5곳의 밝기를 읽고, 화면 밖이거나 가로·세로가 뒤바뀐 좌표를 찾아낸다

# 사용할 것
# cv2.imread흑백, shape, 배열[y, x]
# 비교 연산 and, if / elif / else
# 딕셔너리 .items(), for문, 함수

# 할 일
# ① insidex, y, w, h 함수 : 점이 화면 안이면 True
# ② 화면 안 지점은 밝기를 읽어 200 이상 밝음, 80 미만 어두움, 나머지 보통
# ③ 화면 밖 지점은 x와 y를 바꿔 다시 검사
# ④ 바꿨을 때 화면 안이면 가로·세로 뒤바뀜 의심, 아니면 화면 밖
# ⑤ 정상 지점 수와 수정이 필요한 지점 이름 출력

# 힌트 
# • 화면 안 : 0 x w and 0 y h
# • x가 w와 같아도 화면 밖 마지막 칸은 w-1
# • 흑백 픽셀은 gray[y, x]로 숫자 하나
# • 수정할 지점은 빈 리스트에 append

# 주어진 데이터 / 출력예시 
# gray = cv2.imread(image_path("cctv_day.png"), cv2.IMREAD_GRAYSCALE)
# points = {"안전모": (70, 112), "설비": (260, 180), "창문": (250, 30),"출입문": (112, 280), "비상등": (320, 500)}

# # ── 출력 예──
# 안전모 (70, 112) 밝기 245 밝음
# 설비 (260, 180) 밝기 63 어두움
# 창문 (250, 30) 밝기 246 밝음
# 출입문 (112, 280) 가로·세로 뒤바뀜 의심 → (280, 112)
# 비상등 (320, 500) 화면 밖
# 정상 3곳 / 수정 필요: 출입문, 비상등

import cv2                                                  # 사진을 흑백으로 읽기 위한 OpenCV를 불러온다


def inside(x, y, w, h):                                      # 좌표와 화면의 가로·세로 크기를 받는다
    return 0 <= x < w and 0 <= y < h                          # x는 가로 범위, y는 세로 범위 안인지 검사한다


gray = cv2.imread(image_path("cctv_day.png"), cv2.IMREAD_GRAYSCALE)    # 주어진 주간 사진을 흑백으로 읽는다
if gray is None:                                            # 사진을 읽지 못했는지 확인한다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 파일 경로를 확인하도록 안내한다

h, w = gray.shape                                           # 흑백 배열의 행 수는 높이, 열 수는 너비다
points = {                                                  # 점검 지점의 좌표를 (x, y) 순서로 저장한다
    "안전모": (70, 112),                                     # 안전모를 확인할 좌표다
    "설비": (260, 180),                                      # 설비를 확인할 좌표다
    "창문": (250, 30),                                       # 창문을 확인할 좌표다
    "출입문": (112, 280),                                    # 화면 밖이면 x와 y를 바꾸어 검사한다
    "비상등": (320, 500),                                    # 좌표를 바꿔도 화면 밖인지 검사한다
}
normal_count = 0                                            # 원래 좌표가 화면 안인 정상 지점 수를 센다
needs_fix = []                                              # 좌표 수정이 필요한 지점 이름을 모은다

for name, (x, y) in points.items():                          # 지점 이름과 좌표를 하나씩 꺼낸다
    if inside(x, y, w, h):                                  # 원래 좌표가 화면 안인지 확인한다
        brightness = int(gray[y, x])                        # 배열은 [행, 열], 즉 [y, x] 순서로 밝기를 읽는다
        if brightness >= 200:                               # 밝기가 200 이상이면 밝은 지점이다
            status = "밝음"                                 # 밝기 분류를 저장한다
        elif brightness < 80:                               # 밝기가 80 미만이면 어두운 지점이다
            status = "어두움"                               # 어두운 지점으로 분류한다
        else:                                              # 밝기가 80 이상 200 미만인 경우다
            status = "보통"                                 # 중간 밝기로 분류한다
        print(f"{name} {(x, y)} 밝기 {brightness} {status}")   # 예시 형식으로 좌표와 밝기, 분류를 출력한다
        normal_count += 1                                   # 밝기와 관계없이 좌표가 정상이면 개수를 늘린다
    elif inside(y, x, w, h):                                # 원래 좌표가 화면 밖이면 x와 y를 바꿔 검사한다
        print(f"{name} {(x, y)} 가로·세로 뒤바뀜 의심 → {(y, x)}")  # 바꾼 좌표가 화면 안이면 수정 후보를 안내한다
        needs_fix.append(name)                              # 좌표가 뒤바뀐 것으로 의심되는 지점을 기록한다
    else:                                                  # 원래 좌표와 바꾼 좌표가 모두 화면 밖인 경우다
        print(f"{name} {(x, y)} 화면 밖")                    # 화면 밖 지점임을 출력한다
        needs_fix.append(name)                              # 화면 밖 지점도 수정 목록에 넣는다

print(f"정상 {normal_count}곳 / 수정 필요: {', '.join(needs_fix)}")  # 정상 개수와 수정할 지점 이름을 출력한다
