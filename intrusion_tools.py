# 위험구역 침입 감지판 - 핵심 사진 처리 및 침입 판정 함수 모음
# 구현 순서: 1. 자료읽기 -> 2. 핵심기능 -> 4. 예외 처리 -> 5. 시험하기

import os
import json
import cv2
import numpy as np

# 설정 파일 및 HSV 주황색 안전조끼 범위 (day15/exam_9.py 재사용)
CONFIG = "data/zone_config.json"
LOWER_VEST = np.array([5, 120, 120], dtype=np.uint8)
UPPER_VEST = np.array([20, 255, 255], dtype=np.uint8)
OPEN_KERNEL = np.ones((3, 3), dtype=np.uint8)


# 1. 자료읽기
def read_photo(path):
    """사진 파일을 RGB 배열로 읽는다. 파일이 없거나 읽기에 실패하면 None을 반환한다."""
    if not path or not os.path.exists(path):
        return None
    image = cv2.imread(path)
    if image is None:
        return None
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def load_zones(path):
    """zone_config.json에서 구역 좌표, 기준 크기(base_size), 카메라 이름을 읽는다."""
    with open(path, encoding="utf-8") as file:
        config = json.load(file)
    return config["zones"], config["base_size"], config.get("camera", "")


# 2. 핵심기능 & 예외 처리 보조
def check_ratio(image, base, tolerance=0.01):
    """사진의 가로세로 비율이 기준 크기(base_size)와 일치하는지 검사한다."""
    if image is None:
        return False
    height, width = image.shape[:2]
    base_width, base_height = base
    image_ratio = width / height
    base_ratio = base_width / base_height
    return abs(image_ratio - base_ratio) <= tolerance


def adjust(image, brightness, contrast):
    """원본을 유지한 채 대비를 곱하고 밝기를 더한 뒤 0~255 범위의 uint8 이미지로 반환한다."""
    if image is None:
        return None
    changed = image.astype(np.float32) * contrast + brightness
    return np.clip(changed, 0, 255).astype(np.uint8)


def fit_zone(box, base, image):
    """기준 크기(base)에 정의된 구역 좌표를 현재 사진 크기에 맞게 비례 변환한다."""
    height, width = image.shape[:2]
    scale_x = width / base[0]
    scale_y = height / base[1]
    x1, y1, x2, y2 = box
    fx1 = max(0, min(round(x1 * scale_x), width))
    fy1 = max(0, min(round(y1 * scale_y), height))
    fx2 = max(0, min(round(x2 * scale_x), width))
    fy2 = max(0, min(round(y2 * scale_y), height))
    return (fx1, fy1, fx2, fy2)


def draw_zone(image, box):
    """원본 복사본에 빨간색 ROI 사각형을 그린 사진과 잘라낸 구역 사진을 반환한다."""
    if image is None:
        return None, None
    x1, y1, x2, y2 = box
    result = image.copy()
    thickness = max(2, image.shape[1] // 160)
    # Gradio RGB 배열에서 빨간색은 (255, 0, 0)
    cv2.rectangle(result, (x1, y1), (x2, y2), (255, 0, 0), thickness)
    cropped = image[y1:y2, x1:x2].copy()
    return result, cropped


def check_intrusion(cropped):
    """잘라낸 구역(RGB)에서 주황색 조끼 비율(%)을 계산하고 침입 판정 문구를 반환한다."""
    if cropped is None or cropped.size == 0:
        return 0.0, "안전"
    # Gradio/read_photo 사진은 RGB 배열이므로 반드시 COLOR_RGB2HSV 사용
    hsv = cv2.cvtColor(cropped, cv2.COLOR_RGB2HSV)
    color_mask = cv2.inRange(hsv, LOWER_VEST, UPPER_VEST)
    cleaned = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, OPEN_KERNEL)
    vest_pixels = cv2.countNonZero(cleaned)
    total_pixels = cropped.shape[0] * cropped.shape[1]
    ratio = (vest_pixels / total_pixels) * 100.0

    if ratio < 2.0:
        status = "안전"
    elif ratio < 5.0:
        status = "침입 경고 (작업자 진입 의심)"
    else:
        status = "재확인 필요 (주황색 설비 등 유사색 오탐 가능 · 확대 사진 확인)"
    return ratio, status


# 5. 시험하기 (파일을 직접 실행할 때만 5가지 자동 시험 수행)
if __name__ == "__main__":
    zones, base, camera = load_zones(CONFIG)
    danger_box = zones["위험구역"]
    print(f"=== 위험구역 침입 감지 로직 자동 시험 ({camera}, 기준 {base[0]}x{base[1]}) ===")

    # 시험 1: 주간 사진 (320x240, 작업자 있음)
    day_img = read_photo("data/cctv_day.png")
    day_before = day_img.copy()
    day_ratio_ok = check_ratio(day_img, base)
    day_box = fit_zone(danger_box, base, day_img)
    day_marked, day_crop = draw_zone(day_img, day_box)
    day_pct, day_status = check_intrusion(day_crop)
    print(
        f"[1. 주간] 비율일치={day_ratio_ok} | 구역={day_box} | "
        f"조끼색={day_pct:.2f}% | 판정={day_status} | 원본유지={np.array_equal(day_img, day_before)}"
    )

    # 시험 2: 야간 사진 보정 전후 (320x240)
    night_img = read_photo("data/cctv_night.png")
    night_before = night_img.copy()
    night_box = fit_zone(danger_box, base, night_img)
    _, night_crop_raw = draw_zone(night_img, night_box)
    night_pct_raw, night_status_raw = check_intrusion(night_crop_raw)

    night_adj = adjust(night_img, brightness=0, contrast=3.0)
    _, night_crop_adj = draw_zone(night_adj, night_box)
    night_pct_adj, night_status_adj = check_intrusion(night_crop_adj)
    print(
        f"[2. 야간 보정 전] 밝기={night_img.mean():.1f} | 조끼색={night_pct_raw:.2f}% | 판정={night_status_raw}"
    )
    print(
        f"[2. 야간 보정 후(대비3.0)] 밝기={night_adj.mean():.1f} | 조끼색={night_pct_adj:.2f}% | "
        f"판정={night_status_adj} | 원본유지={np.array_equal(night_img, night_before)}"
    )

    # 시험 3: 640x480 고해상도 야간 사진 (보정 전후 및 좌표 2배 확장 확인)
    night640_img = read_photo("data/cctv_night_640.png")
    n640_ratio_ok = check_ratio(night640_img, base)
    n640_box = fit_zone(danger_box, base, night640_img)
    _, n640_crop_raw = draw_zone(night640_img, n640_box)
    n640_pct_raw, n640_status_raw = check_intrusion(n640_crop_raw)

    n640_adj = adjust(night640_img, brightness=0, contrast=3.0)
    _, n640_crop_adj = draw_zone(n640_adj, n640_box)
    n640_pct_adj, n640_status_adj = check_intrusion(n640_crop_adj)
    print(
        f"[3. 640 고해상도] 비율일치={n640_ratio_ok} | 구역={n640_box} | "
        f"보정전={n640_pct_raw:.2f}%({n640_status_raw}) -> 보정후={n640_pct_adj:.2f}%({n640_status_adj})"
    )

    # 시험 4: 주황색 설비 사진 (320x240, 작업자 없음)
    orange_img = read_photo("data/cctv_orange.png")
    orange_box = fit_zone(danger_box, base, orange_img)
    _, orange_crop = draw_zone(orange_img, orange_box)
    orange_pct, orange_status = check_intrusion(orange_crop)
    print(
        f"[4. 주황설비] 비율일치={check_ratio(orange_img, base)} | 구역={orange_box} | "
        f"조끼색={orange_pct:.2f}% | 판정={orange_status}"
    )

    # 시험 5: 예외 처리 (None 사진 및 320x180 비율 불일치 사진)
    none_img = read_photo("data/not_found.png")
    none_ratio_ok = check_ratio(none_img, base)
    none_adj = adjust(none_img, 20, 2.0)
    none_draw = draw_zone(none_img, danger_box)
    wide_img = np.zeros((180, 320, 3), dtype=np.uint8)
    wide_ratio_ok = check_ratio(wide_img, base)
    print(
        f"[5. 예외-None] read_photo={none_img} | check_ratio={none_ratio_ok} | "
        f"adjust={none_adj} | draw_zone={none_draw}"
    )
    print(
        f"[5. 예외-320x180 비율불일치] 사진크기={wide_img.shape[1]}x{wide_img.shape[0]} | "
        f"기준={base[0]}x{base[1]} | check_ratio={wide_ratio_ok}"
    )
