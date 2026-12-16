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


# ②. 설치방향보정과구역좌표복원
# 목표: 뒤집혀 설치된 카메라 화면을 바로잡고, 뒤집힌 화면에서 찾은 작업자 좌표도 바른 화면의 좌표로 되돌린다

# 사용할 것
# cv2.flip, cv2.rotate, if / elif
# w - x2, w - x1, h - y2, h - y1
# 슬라이싱, ==, .all()
# 딕셔너리, 함수가 값 2개 반환

# 할 일
# ① fix_view(img, mode) : "mirror" 좌우 반전, "upside" 180도 회전, "normal" 그대로
# ② fix_box(box, mode, w, h) : 같은 방식으로 좌표도 되돌리기
# ③ 카메라 3대의 화면과 좌표를 보정하고 좌표 출력
# ④ 보정 화면이 기준 화면과 같은지, 자른 작업자가 같은지 각각 확인
# ⑤ 화면만 고치고 좌표를 안 고치면 어떻게 되는지 CAM05로 비교

#  주어진 데이터 
# base = cv2.imread(image_path("cctv_day.png")) # 바르게 설치된 기준 화면
# worker = base[106:200, 60:82] # 기준 화면의 작업자
# cameras = {"CAM01": (image_path("cctv_day.png"), "normal", (60, 106, 82, 200)),
#            "CAM02": (image_path("cam_mirror.png"), "mirror", (238, 106, 260, 200)),
#            "CAM05": (image_path("cam_upside.png"), "upside", (238, 40, 260, 134))}
# # ── 출력 예 ──
# CAM01 normal: (60, 106, 82, 200) → (60, 106, 82, 200)
# 화면 일치 True / 작업자 일치 True
# CAM02 mirror: (238, 106, 260, 200) → (60, 106, 82, 200)
# 화면 일치 True / 작업자 일치 True
# CAM05 upside: (238, 40, 260, 134) → (60, 106, 82, 200)
# 화면 일치 True / 작업자 일치 True
# 좌표를 안 고치면 평균 138.5 (작업자 123.9)

import cv2                                                      # 화면 반전과 회전에 사용할 OpenCV를 불러온다


def fix_view(img, mode):                                        # 설치 방향에 맞게 화면을 보정한다
    if mode == "mirror":                                       # 좌우가 뒤집힌 카메라인 경우다
        return cv2.flip(img, 1)                                 # 좌우 반전으로 기준 화면 방향을 복원한다
    elif mode == "upside":                                     # 위아래가 뒤집혀 설치된 카메라인 경우다
        return cv2.rotate(img, cv2.ROTATE_180)                   # 화면을 180도 회전한다
    elif mode == "normal":                                     # 정상 방향으로 설치된 카메라인 경우다
        return img                                             # 원본 화면을 그대로 반환한다
    else:                                                      # 지정한 세 가지 모드가 아닌 경우다
        raise ValueError(f"지원하지 않는 모드: {mode}")           # 모드 입력 오류를 알린다


def fix_box(box, mode, w, h):                                   # 화면과 같은 방식으로 작업자 구역 좌표를 보정한다
    x1, y1, x2, y2 = box                                       # 좌상단과 우하단 좌표를 꺼낸다
    if mode == "mirror":                                       # 좌우 반전이면 가로 좌표만 바꾼다
        return (w - x2, y1, w - x1, y2)                        # 슬라이싱의 끝 좌표는 포함되지 않으므로 w에서 뺀다
    elif mode == "upside":                                     # 180도 회전이면 가로와 세로 좌표를 모두 바꾼다
        return (w - x2, h - y2, w - x1, h - y1)                # 바뀐 좌상단과 우하단을 순서대로 반환한다
    elif mode == "normal":                                     # 정상 방향이면 좌표를 바꿀 필요가 없다
        return box                                             # 기존 좌표를 그대로 반환한다
    else:                                                      # 잘못된 보정 모드가 들어온 경우다
        raise ValueError(f"지원하지 않는 모드: {mode}")           # 좌표 보정 모드 오류를 알린다


def fix_camera(img, box, mode):                                 # 카메라 한 대의 화면과 좌표를 함께 보정한다
    h, w = img.shape[:2]                                       # 배열에서 화면의 높이와 너비를 구한다
    return fix_view(img, mode), fix_box(box, mode, w, h)         # 보정 화면과 보정 좌표 두 값을 반환한다


base = cv2.imread(image_path("cctv_day.png"))                          # 바르게 설치된 기준 화면을 읽는다
if base is None:                                               # 기준 이미지를 읽었는지 확인한다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 이미지가 없으면 경로 확인을 안내한다
worker = base[106:200, 60:82]                                   # 기준 화면에서 작업자 구역을 잘라 둔다
cameras = {                                                    # 카메라별 이미지 경로와 설치 방향, 작업자 좌표다
    "CAM01": (image_path("cctv_day.png"), "normal", (60, 106, 82, 200)),  # 정상 방향 카메라다
    "CAM02": (image_path("cam_mirror.png"), "mirror", (238, 106, 260, 200)),  # 좌우 반전 카메라다
    "CAM05": (image_path("cam_upside.png"), "upside", (238, 40, 260, 134)),  # 180도 뒤집힌 카메라다
}

for name, (path, mode, box) in cameras.items():                  # 카메라별 데이터를 하나씩 꺼낸다
    img = cv2.imread(path)                                     # 해당 카메라의 이미지를 읽는다
    if img is None:                                            # 이미지 파일을 정상적으로 읽었는지 확인한다
        raise FileNotFoundError(f"{path} 파일을 확인하세요.")    # 읽지 못한 파일의 경로를 안내한다
    fixed, fixed_box = fix_camera(img, box, mode)               # 함수가 반환한 화면과 좌표 두 값을 받는다
    x1, y1, x2, y2 = fixed_box                                 # 보정된 작업자 구역의 좌표를 꺼낸다
    fixed_worker = fixed[y1:y2, x1:x2]                          # 보정 화면에서 보정 좌표로 작업자를 자른다
    same_view = fixed.shape == base.shape and (fixed == base).all()  # 크기와 모든 픽셀이 기준 화면과 같은지 검사한다
    same_worker = fixed_worker.shape == worker.shape and (fixed_worker == worker).all()  # 작업자 영역도 크기와 픽셀을 비교한다
    print(f"{name} {mode}: {box} → {fixed_box}")                # 보정 전 좌표와 보정 후 좌표를 출력한다
    print(f"화면 일치 {same_view} / 작업자 일치 {same_worker}")  # 화면 및 작업자 비교 결과를 출력한다
    if name == "CAM05":                                        # 화면만 보정하고 좌표를 그대로 쓰는 경우를 비교한다
        x1, y1, x2, y2 = box                                   # 보정하지 않은 기존 좌표를 다시 꺼낸다
        wrong_worker = fixed[y1:y2, x1:x2]                     # 바른 화면에서 잘못된 좌표로 영역을 자른다
        print(f"좌표를 안 고치면 평균 {wrong_worker.mean():.1f} (작업자 {worker.mean():.1f})")  # 잘못 자른 영역과 기준 작업자의 평균을 비교한다

