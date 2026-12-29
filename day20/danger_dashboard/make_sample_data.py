# 시연용 위험구역 침입/정상 테스트 데이터 생성기 (make_sample_data.py)
# 정상 2종 + 침범 1명 / 2명 / 3명 / 4명 + 야간 침범 + 주황 설비(재확인) = 총 8종 생성 및 ZIP 묶음

import os
import zipfile
import cv2
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORK_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
DATA_DIR = os.path.join(WORK_DIR, "data")
OUT_DIR = os.path.join(DATA_DIR, "zone_samples")
DEMO_DIR = os.path.join(DATA_DIR, "demo_samples")
ZIP_PATH = os.path.join(BASE_DIR, "docs", "시연용_CCTV_이미지_모음.zip")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(DEMO_DIR, exist_ok=True)

day = cv2.imread(os.path.join(DATA_DIR, "cctv_day.png"))
orange = cv2.imread(os.path.join(DATA_DIR, "cctv_orange.png"))
if day is None or orange is None:
    raise FileNotFoundError("data/cctv_day.png 또는 data/cctv_orange.png 파일이 필요합니다.")

# 1. 작업자 스프라이트와 깨끗한 배경 패치 추출
worker_small = day[148:217, 190:208].copy()   # (69, 18, 3)
floor_patch = day[148:217, 210:228].copy()    # 위험구역 빈 바닥 패치
bg_color = np.median(floor_patch.reshape(-1, 3), axis=0)

base_safe_passage = day.copy()
base_safe_passage[148:217, 190:208] = floor_patch

passage_patch = day[104:202, 100:127].copy()
base_empty_all = base_safe_passage.copy()
base_empty_all[104:202, 57:84] = passage_patch


def place_worker(img, x, y, sprite=worker_small):
    """배경 픽셀을 제외하고 작업자(안전모·조끼·바지)만 깔끔하게 배치한다."""
    out = img.copy()
    h, w = sprite.shape[:2]
    diff = np.abs(sprite.astype(np.float32) - bg_color).sum(axis=2)
    mask = diff > 45
    roi = out[y : y + h, x : x + w]
    roi[mask] = sprite[mask]
    out[y : y + h, x : x + w] = roi
    return out


def make_night(img, factor=0.33):
    """주간 사진을 야간 저조도(평균 밝기 약 45)로 어둡게 변환한다."""
    return np.clip(img.astype(np.float32) * factor, 0, 255).astype(np.uint8)


# 2. 정상 2종 + 침범 1/2/3/4명 + 야간 + 주황 설비 이미지 생성
img_safe_passage = base_safe_passage.copy()
img_safe_outside_near = place_worker(
    place_worker(base_safe_passage, 118, 128), 152, 150
)  # 통로 + 위험구역 바로 바깥(x=152, 위험구역 시작 x=180 밖)에 작업자 여러 명 위치
img_safe_empty = base_empty_all.copy()
img_intrude_1 = day.copy()
img_intrude_center = place_worker(base_safe_passage, 218, 146)
img_intrude_2 = place_worker(day, 224, 146)
img_intrude_3 = place_worker(place_worker(day, 226, 146), 274, 148)

# 4명 동시 침입 (서로 겹치지 않게 x=186, 215, 245, 276 배치)
img_intrude_4 = base_safe_passage.copy()
for wx, wy in [(186, 148), (215, 145), (245, 149), (276, 146)]:
    img_intrude_4 = place_worker(img_intrude_4, wx, wy)

img_night_safe = make_night(base_safe_passage, factor=0.33)
img_night_intrude_1 = make_night(day, factor=0.33)
img_right_640 = cv2.resize(
    place_worker(base_safe_passage, 276, 148), (640, 480), interpolation=cv2.INTER_NEAREST
)

# 기존 zone_samples 저장
zone_files = {
    "A_safe_empty_zone.png": img_safe_passage,
    "A_intrusion_left.png": img_intrude_1,
    "B_intrusion_center.png": img_intrude_center,
    "B_night_safe.png": img_night_safe,
    "C_intrusion_right_640.png": img_right_640,
    "C_intrusion_two_workers.png": img_intrude_2,
    "C_intrusion_three_workers.png": img_intrude_3,
    "C_intrusion_four_workers.png": img_intrude_4,
    "D_safe_all_empty.png": img_safe_empty,
    "D_recheck_orange_machine.png": orange.copy(),
}
for name, img in zone_files.items():
    cv2.imwrite(os.path.join(OUT_DIR, name), img)

# 기존 demo_samples 정리 후 번호순 8종 저장
for old in os.listdir(DEMO_DIR):
    if old.endswith(".png"):
        os.remove(os.path.join(DEMO_DIR, old))

demo_files = {
    "01_정상_통로작업자.png": img_safe_passage,
    "02_정상_위험구역밖_다수.png": img_safe_outside_near,
    "03_정상_전원부재.png": img_safe_empty,
    "04_침범_1명.png": img_intrude_1,
    "05_침범_2명.png": img_intrude_2,
    "06_침범_3명.png": img_intrude_3,
    "07_침범_4명.png": img_intrude_4,
    "08_야간_침범_1명.png": img_night_intrude_1,
    "09_재확인_주황설비.png": orange.copy(),
}

saved_paths = []
for name, img in demo_files.items():
    path = os.path.join(DEMO_DIR, name)
    ok, buf = cv2.imencode(".png", img)
    if not ok:
        raise OSError(f"인코딩 실패: {path}")
    buf.tofile(path)
    saved_paths.append((name, path))
    print(f"생성 완료: {path} ({img.shape[1]}x{img.shape[0]})")

# 한 번에 받기 편하도록 ZIP 압축 파일도 함께 생성
with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
    for name, path in saved_paths:
        zf.write(path, arcname=name)
print(f"ZIP 묶음 생성 완료: {os.path.abspath(ZIP_PATH)}")
