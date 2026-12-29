# 위험구역 침입 감지판 - 통합 핵심 모듈 (danger_core.py)
# 기능: 1. 자료읽기 / 2. 사진 침입 감지 + A~D 구역 현황 / 3. 과거 이력 조회·차트·다운로드 / 4. 예외 처리 / 5. 자동 시험
# 기존 코드 재사용:
#   - day19/photo_tools.py (read_photo, load_zones, fit_zone)
#   - day19_2/event_stats.py (load_events, filter_events, count_by, count_by_hour)
#   - day14/zone_blend_view.py (addWeighted 반투명 구역 표시)
#   - day15/exam_9.py (HSV 조끼 색 범위 및 MORPH_OPEN 잡음 제거)

import os
import sys
import json
from datetime import datetime
import cv2
import numpy as np
import pandas as pd
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORK_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
if WORK_DIR not in sys.path:
    sys.path.insert(0, WORK_DIR)

from day19.photo_tools import read_photo, load_zones, fit_zone
from day19_2.event_stats import load_events, filter_events, count_by, count_by_hour

# 공용 데이터 경로 및 상수
DATA_DIR = os.path.join(WORK_DIR, "data")
ZONE_CONFIG_PATH = os.path.join(DATA_DIR, "zone_config.json")
EVENTS_PATH = os.path.join(DATA_DIR, "events.csv")
SAVE_DIR = os.path.join(BASE_DIR, "outputs")
INTRUSION_KIND = "위험구역 침범"
ALL = "전체"

# 안전조끼 주황색 HSV 범위 및 잡음 제거 커널 (day15/exam_9.py 기준)
LOWER_VEST = np.array([5, 120, 120], dtype=np.uint8)
UPPER_VEST = np.array([20, 255, 255], dtype=np.uint8)
OPEN_KERNEL = np.ones((3, 3), dtype=np.uint8)

# 현장 A·B·C·D 4개 구역 확장 테스트 샘플 (동일한 zone_config.json 위험구역 좌표 공유)
ZONE_SAMPLES = [
    {"label": "A구역 · 안전 (위험구역 비어 있음)", "tag": "A-ZONE SAFE", "path": "data/zone_samples/A_safe_empty_zone.png", "gain": 1.0},
    {"label": "A구역 · 침입 (좌측 진입)", "tag": "A-ZONE LEFT", "path": "data/zone_samples/A_intrusion_left.png", "gain": 1.0},
    {"label": "B구역 · 침입 (중앙 진입)", "tag": "B-ZONE CENTER", "path": "data/zone_samples/B_intrusion_center.png", "gain": 1.0},
    {"label": "B구역 · 야간 안전 (보정 확인용)", "tag": "B-ZONE NIGHT", "path": "data/zone_samples/B_night_safe.png", "gain": 1.0},
    {"label": "C구역 · 침입 (우측 · 640 고해상도)", "tag": "C-ZONE 640", "path": "data/zone_samples/C_intrusion_right_640.png", "gain": 1.0},
    {"label": "C구역 · 침입 (2명 동시 진입)", "tag": "C-ZONE 2-WORKERS", "path": "data/zone_samples/C_intrusion_two_workers.png", "gain": 1.0},
    {"label": "D구역 · 안전 (전원 부재)", "tag": "D-ZONE EMPTY", "path": "data/zone_samples/D_safe_all_empty.png", "gain": 1.0},
    {"label": "D구역 · 오탐 주의 (주황 설비)", "tag": "D-ZONE MACHINE", "path": "data/zone_samples/D_recheck_orange_machine.png", "gain": 1.0},
]
SAMPLE_PHOTOS = [item["path"] for item in ZONE_SAMPLES] + ["data/cctv_night.png", "data/cctv_night_640.png"]

# 빠른 기간 선택 딕셔너리 (day19_2 기준)
PERIODS = {
    "전체": ("2026-11-02", "2026-11-13"),
    "첫째 주": ("2026-11-02", "2026-11-08"),
    "둘째 주": ("2026-11-09", "2026-11-13"),
    "마지막 날": ("2026-11-13", "2026-11-13"),
}

# 요일 이름 및 색상 (블랙 테마)
WEEKDAY_NAMES = ["월", "화", "수", "목", "금", "토", "일"]
WEEKDAY_COLORS = {
    "월": "#38BDF8",
    "화": "#38BDF8",
    "수": "#38BDF8",
    "목": "#38BDF8",
    "금": "#38BDF8",
    "토": "#64748B",
    "일": "#64748B",
}


# =====================================================================
# [핵심 기능 1] 자료 읽기 — 설정(zone_config.json)과 과거 이력(events.csv) 불러오기
# =====================================================================
def load_camera_config(path=ZONE_CONFIG_PATH):
    """zone_config.json에서 위험구역 좌표(zones), 기준 크기(320x240), 카메라 이름(CAM-03)을 읽는다."""
    zones, base = load_zones(path)
    with open(path, encoding="utf-8") as file:
        camera = json.load(file).get("camera", "CAM-03")
    return zones, base, camera


def safe_read_photo(path):
    """사진 파일을 RGB 배열로 읽는다. 파일이 없으면 오류 대신 None 반환(예외 처리)."""
    if not path:
        return None
    resolved = path if os.path.exists(path) else os.path.join(WORK_DIR, path)
    if not os.path.exists(resolved):
        return None
    return read_photo(resolved)


def load_intrusion_events(path=EVENTS_PATH):
    """events.csv에서 전체 이벤트, '위험구역 침범' 전용 표, 구역 목록을 읽고 빈 칸을 안전하게 채운다."""
    events = load_events(path)
    events["구역"] = events["구역"].fillna("구역 미상")
    events["유형"] = events["유형"].fillna("유형 미상")
    intrusions = filter_events(events, kind=INTRUSION_KIND)
    stat_zones = [ALL] + sorted(events["구역"].unique().tolist())
    return events, intrusions, stat_zones


# =====================================================================
# [핵심 기능 2·3·5] 야간 밝기 보정 · 비율 예외 검사 · HSV/윤곽선 침입 판정
# =====================================================================
def brighten_night(image, gain):
    """[야간 보정] 원본을 건드리지 않고 밝기 배율(3.0)을 곱한 뒤 0~255 범위로 자른다(np.clip)."""
    if image is None:
        return None
    changed = image.astype(np.float32) * float(gain)
    return np.clip(changed, 0, 255).astype(np.uint8)


def check_ratio(image, base, tolerance=0.01):
    """[예외 처리] 업로드 사진의 가로세로 비율이 기준(320x240, 4:3)과 일치하는지 검사한다."""
    if image is None:
        return False
    height, width = image.shape[:2]
    base_w, base_h = base
    return abs((width / height) - (base_w / base_h)) <= tolerance


def judge_intrusion(cropped, zone_name, avg_brightness):
    """
    [핵심 기능 5] 잘라낸 위험구역(cropped)에서 침입 인원 수와 설비 오탐을 판별한다.
    1) RGB -> HSV 변환 후 주황색 조끼 범위(LOWER_VEST~UPPER_VEST) 추출
    2) MORPH_OPEN으로 자잘한 점 잡음 제거
    3) findContours + boundingRect로 덩어리 모양 비교:
       - 세로형(높이 >= 너비): 서 있는 작업자 조끼 -> '침범 - N명' (1~4명 구분)
       - 가로형(너비 > 높이): 주황색 설비 덮개 등 -> '재확인 필요' (오탐 분리)
    """
    if cropped is None or cropped.size == 0:
        return 0.0, "정상", "정상 (침범 없음)", "SAFE (0.0%)", (35, 200, 95), "구역이 비어 있습니다.", []

    # ① HSV 색상 추출 + 잡음 제거 (Day 15)
    hsv = cv2.cvtColor(cropped, cv2.COLOR_RGB2HSV)
    color_mask = cv2.inRange(hsv, LOWER_VEST, UPPER_VEST)
    cleaned = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, OPEN_KERNEL)
    vest_pixels = cv2.countNonZero(cleaned)
    ratio = (vest_pixels / cleaned.size) * 100.0

    # ② 윤곽선 모양으로 '작업자(세로형)'와 '주황 설비 덮개(가로형)' 분리 (Day 15)
    contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    min_area = max(80, int(cleaned.size * 0.008))
    worker_boxes = []
    object_boxes = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < min_area:
            continue
        bx, by, bw, bh = cv2.boundingRect(cnt)
        if bh >= bw:
            worker_boxes.append((bx, by, bw, bh))   # 세로로 긴 덩어리 = 작업자 1명
        else:
            object_boxes.append((bx, by, bw, bh))   # 가로로 넓은 덩어리 = 설비 오탐 의심

    if avg_brightness < 75.0:
        return (
            ratio,
            "야간 보정 필요",
            "어두운 사진 (야간 밝기 보정 필요)",
            f"DARK: ADJUST ({ratio:.1f}%)",
            (235, 200, 30),
            "화면이 어둡습니다. 야간 밝기 보정 배율을 3.0 근처로 올려 다시 확인하세요.",
            [],
        )

    if zone_name == "위험구역":
        if len(worker_boxes) > 0:
            cnt_txt = f"{len(worker_boxes)}명"
            return (
                ratio,
                f"침범 - {cnt_txt}",
                f"침범 - {cnt_txt} (위험구역 내 작업자 진입 감지)",
                f"ALERT: {len(worker_boxes)} INTRUDER ({ratio:.1f}%)",
                (255, 45, 45),
                f"위험구역 내 작업자 {cnt_txt} 침범이 감지되었습니다. 즉시 작업 중단 및 안전 조치가 필요합니다.",
                worker_boxes,
            )
        if len(object_boxes) > 0 or ratio >= 2.0:
            return (
                ratio,
                "재확인 필요",
                "재확인 필요 (주황색 설비 등 유사색 물체 감지)",
                f"RECHECK ({ratio:.1f}%)",
                (255, 160, 0),
                "작업자 형태가 아닌 가로형 주황색 물체(설비 덮개 등)가 감지되었습니다. 구역 확대 사진을 눈으로 확인하세요.",
                object_boxes,
            )
        return (
            ratio,
            "정상",
            "정상 (위험구역 침범 없음)",
            f"NORMAL ({ratio:.1f}%)",
            (35, 200, 95),
            "위험구역 내 침범이 감지되지 않았습니다.",
            [],
        )

    if len(worker_boxes) > 0 or ratio >= 2.0:
        cnt_txt = f"{max(1, len(worker_boxes))}명"
        return (
            ratio,
            f"정상 (통로 {cnt_txt})",
            f"정상 ('{zone_name}' 구역 작업자 {cnt_txt} 통행)",
            f"NORMAL: {max(1, len(worker_boxes))} ({ratio:.1f}%)",
            (56, 189, 248),
            f"허용된 '{zone_name}' 구역에서 작업자 {cnt_txt} 통행이 확인되었습니다.",
            worker_boxes,
        )
    return (
        ratio,
        "정상",
        f"정상 ('{zone_name}' 비어 있음)",
        f"NORMAL ({ratio:.1f}%)",
        (35, 200, 95),
        f"'{zone_name}' 구역이 비어 있습니다.",
        [],
    )


def draw_danger_overlay(image, box, camera, badge, border_color, is_alert=False, detect_boxes=None):
    """[핵심 기능 6] 반투명 위험구역 색칠(addWeighted) + 작업자 탐지 박스 + 경고 외곽 테두리 + 하단 상태 바를 그린다."""
    view = image.copy()
    height, width = view.shape[:2]
    x1, y1, x2, y2 = box

    # ① 위험구역 내부 반투명 색칠 (침범=빨강, 정상=초록, 재확인=주황)
    overlay = view.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), border_color, -1)
    alpha = 0.28 if is_alert else 0.16
    view = cv2.addWeighted(overlay, alpha, view, 1.0 - alpha, 0)
    roi_thick = max(2, width // 140)
    cv2.rectangle(view, (x1, y1), (x2, y2), border_color, roi_thick)

    # ② 위험구역 안에서 탐지된 작업자/물체 위치마다 흰색 사각형 표시
    if detect_boxes:
        box_thick = max(2, width // 160)
        for bx, by, bw, bh in detect_boxes:
            cv2.rectangle(
                view,
                (x1 + bx - 2, y1 + by - 2),
                (x1 + bx + bw + 2, y1 + by + bh + 2),
                (255, 255, 255),
                box_thick,
            )

    # ③ 사진 바깥쪽 전체 경고 테두리 (침범 시 더 두껍게 강조)
    outer_thick = max(6 if is_alert else 3, width // (55 if is_alert else 100))
    cv2.rectangle(view, (0, 0), (width - 1, height - 1), border_color, outer_thick)

    # ④ 하단 관제 상태 바 (Gradio 우측 상단 버튼과 겹치지 않도록 맨 아래 배치)
    bar_h = max(22, height // 10)
    bar_y1 = height - bar_h - outer_thick
    bar_y2 = height - outer_thick
    cv2.rectangle(
        view,
        (outer_thick, bar_y1),
        (width - outer_thick, bar_y2),
        (15, 23, 42),
        -1,
    )
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = max(0.42, width / 720.0)
    text_thick = max(1, round(width / 360.0))
    text_y = bar_y1 + int(bar_h * 0.72)

    cv2.putText(
        view, camera, (outer_thick + 8, text_y), font, font_scale, (226, 232, 240), text_thick, cv2.LINE_AA
    )
    (bw, _), _ = cv2.getTextSize(badge, font, font_scale, text_thick)
    badge_x = max(outer_thick + 8, width - outer_thick - bw - 8)
    cv2.putText(
        view, badge, (badge_x, text_y), font, font_scale, border_color, text_thick, cv2.LINE_AA
    )
    return view


def analyze_cctv(photo, zone_name, zones, base, camera="CAM-03"):
    """
    [메인 분석 파이프라인] 사진 1장이 들어오면 아래 순서로 자동 판정한다.
    1) 예외 검사 (None / 비율 오류 차단)
    2) 야간 자동 판별 (평균 밝기 75 미만 -> 자동으로 3배 밝기 보정)
    3) 사진 크기에 맞춰 위험구역(ROI) 좌표 자동 환산 및 자르기
    4) HSV + 윤곽선으로 침입 인원 / 정상 / 재확인 필요 판정
    5) 결과 오버레이 그리기 + 창에 꽉 차도록 확대 반환
    """
    # [예외 1] 사진을 올리지 않은 경우 (None)
    if photo is None:
        return {
            "marked": None,
            "cropped": None,
            "status": "대기 중",
            "zone_text": zone_name or "-",
            "ratio_text": "-",
            "size_text": "-",
            "summary": "사진을 먼저 올려 주세요.",
        }

    # [예외 2] 설정에 없는 구역 이름이 들어온 경우
    if not zone_name or zone_name not in zones:
        return {
            "marked": None,
            "cropped": None,
            "status": "구역 오류",
            "zone_text": "-",
            "ratio_text": "-",
            "size_text": "-",
            "summary": f"확인할 구역을 선택해 주세요. (없는 구역: {zone_name})",
        }

    # [예외 3] 기준(320x240, 4:3)과 가로세로 비율이 다른 사진 차단
    height, width = photo.shape[:2]
    if not check_ratio(photo, base):
        return {
            "marked": None,
            "cropped": None,
            "status": "비율 오류",
            "zone_text": zone_name,
            "ratio_text": "-",
            "size_text": f"{width}x{height}",
            "summary": (
                f"기준({base[0]}x{base[1]})과 가로세로 비율이 다른 사진입니다: {width}x{height}\n"
                "기준과 같은 4:3 비율의 CCTV 사진을 올려 주세요."
            ),
        }

    # [핵심 기능 3] 야간 자동 판별 및 3배 보정 (슬라이더 없이 평균 밝기 75 미만이면 자동 적용)
    avg_before = float(photo.mean())
    if avg_before < 75.0:
        gain = 3.0
        adjusted = brighten_night(photo, gain)
        night_note = "야간 자동 보정(x3.0) 적용"
    else:
        gain = 1.0
        adjusted = photo.copy()
        night_note = "주간 원본 그대로 판정"

    # [핵심 기능 4] 다해상도(320x240, 640x480 등) 위험구역 좌표 자동 환산 및 잘라내기
    box = fit_zone(zones[zone_name], base, photo)
    x1, y1, x2, y2 = box
    cropped = adjusted[y1:y2, x1:x2].copy()

    # [핵심 기능 5·6] 침입 인원 판정 및 빨간/초록 오버레이 이미지 생성
    avg_after = float(adjusted.mean())
    ratio, short_status, detail_status, badge, border_color, action_note, detect_boxes = judge_intrusion(
        cropped, zone_name, avg_after
    )
    marked = draw_danger_overlay(
        adjusted,
        box,
        camera,
        badge,
        border_color,
        is_alert=short_status.startswith("침범"),
        detect_boxes=detect_boxes,
    )

    # [핵심 기능 6] 대시보드 우측 창에 꽉 차고 또렷하게 보이도록 확대 (INTER_NEAREST)
    marked_view = (
        cv2.resize(marked, (640, 480), interpolation=cv2.INTER_NEAREST)
        if width < 640
        else marked
    )
    crop_h, crop_w = cropped.shape[:2]
    crop_scale = max(1, round(520 / max(1, crop_w)))
    cropped_view = (
        cv2.resize(cropped, None, fx=crop_scale, fy=crop_scale, interpolation=cv2.INTER_NEAREST)
        if crop_scale > 1
        else cropped
    )

    summary = (
        f"[판정] {detail_status}\n"
        f"[구역] {camera} / {zone_name} ({x2 - x1}x{y2 - y1})\n"
        f"[조끼 색 비율] {ratio:.1f}%  |  [사진 크기] {width}x{height}\n"
        f"[밝기 처리] {avg_before:.0f} -> {avg_after:.0f} ({night_note})\n"
        f"[안내] {action_note}"
    )
    return {
        "marked": marked_view,
        "cropped": cropped_view,
        "status": short_status,
        "zone_text": f"{zone_name} ({x2 - x1}x{y2 - y1})",
        "ratio_text": f"{ratio:.1f}%",
        "size_text": f"{width}x{height} (밝기 {avg_after:.0f})",
        "summary": summary,
    }


def build_zone_board(zones, base, zone_name="위험구역"):
    """현장 A·B·C·D 4개 구역의 참고 CCTV 현황 이미지를 리스트로 반환한다."""
    board_images = []
    for item in ZONE_SAMPLES:
        img = safe_read_photo(item["path"])
        res = analyze_cctv(img, zone_name, zones, base, camera=item["tag"])
        board_images.append(res["marked"])
    return board_images


# =====================================================================
# [핵심 기능 7] 실시간 기록 누적 · CSV(엑셀용) / JSON 파일 저장
# =====================================================================
def save_result_image(marked_image, folder=SAVE_DIR, filename="danger_result.png"):
    """분석 결과 사진(RGB)을 BGR로 변환해 PNG로 저장하고 (파일경로, 안내문구)를 반환한다."""
    if marked_image is None:
        return None, "저장할 결과가 없습니다. 먼저 분석을 실행해 주세요."
    os.makedirs(folder, exist_ok=True)
    save_path = os.path.join(folder, filename)
    ok = cv2.imwrite(save_path, cv2.cvtColor(marked_image, cv2.COLOR_RGB2BGR))
    if not ok:
        return None, f"이미지 저장에 실패했습니다: {save_path}"
    return save_path, f"결과 이미지 저장 완료 (아래에서 다운로드 가능): {save_path}"


def append_live_intrusion(events_df, status_text, zone_label="A구역"):
    """침범이 감지된 경우 누적 이벤트 DataFrame에 새 '위험구역 침범' 1건을 추가해 새 DataFrame을 반환한다."""
    live_cnt = int(events_df["이벤트ID"].astype(str).str.startswith("LIVE-").sum()) + 1
    now_ts = pd.Timestamp(datetime.now().replace(second=0, microsecond=0))
    new_row = pd.DataFrame(
        [
            {
                "이벤트ID": f"LIVE-{live_cnt:03d}",
                "시각": now_ts,
                "구역": zone_label,
                "유형": INTRUSION_KIND,
                "작업자번호": status_text,
                "신뢰도": 1.0,
                "사진": "uploaded.png",
            }
        ]
    )
    return pd.concat([events_df, new_row], ignore_index=True)


def append_today_log(history, status_text, ratio_text, size_text):
    """오늘 점검한 결과를 기록 리스트 맨 위에 추가한다."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = {
        "점검시각": now_str,
        "판정": status_text,
        "조끼비율": ratio_text,
        "사진정보": size_text,
    }
    updated = [row] + list(history)
    return updated, pd.DataFrame(updated)


def export_dataframe_csv(df, folder=SAVE_DIR, filename="intrusion_history.csv"):
    """조회된 이력 표를 UTF-8-SIG CSV로 저장하고 (파일경로, 안내문구)를 반환한다."""
    if df is None or len(df) == 0:
        return None, "다운로드할 이력 데이터가 없습니다."
    os.makedirs(folder, exist_ok=True)
    save_path = os.path.join(folder, filename)
    df.to_csv(save_path, index=False, encoding="utf-8-sig")
    return save_path, f"CSV 생성 완료 ({len(df)}건): {save_path}"


def export_dataframe_json(df, folder=SAVE_DIR, filename="intrusion_history.json"):
    """조회된 이력 표를 UTF-8 JSON(딕셔너리 리스트)으로 저장하고 (파일경로, 안내문구)를 반환한다."""
    if df is None or len(df) == 0:
        return None, "다운로드할 이력 데이터가 없습니다."
    os.makedirs(folder, exist_ok=True)
    save_path = os.path.join(folder, filename)
    records = df.to_dict(orient="records")
    with open(save_path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
    return save_path, f"JSON 생성 완료 ({len(df)}건): {save_path}"


# =====================================================================
# [핵심 기능 8] 과거 침범 이력 조회 · 시간대별 선 / 요일별 막대 차트 생성
# =====================================================================
def format_list_view(df, columns=None, short_time=False):
    """최근 순 정렬, 시각 포맷, 빈 작업자번호 '미확인' 처리한 표를 반환한다."""
    if columns is None:
        columns = ["이벤트ID", "시각", "유형", "작업자번호", "신뢰도"]
    if len(df) == 0:
        return pd.DataFrame(columns=columns)
    view = df[columns].copy()
    view = view.sort_values("시각", ascending=False)
    time_fmt = "%m-%d %H:%M" if short_time else "%Y-%m-%d %H:%M"
    view["시각"] = view["시각"].dt.strftime(time_fmt)
    if "작업자번호" in view.columns:
        view["작업자번호"] = view["작업자번호"].fillna("미확인")
    if "신뢰도" in view.columns:
        view["신뢰도"] = view["신뢰도"].fillna(0).round(2)
    return view.reset_index(drop=True)


def query_intrusions(events, start, end, zone=ALL):
    """기간과 구역 조건을 검증한 뒤 '위험구역 침범' 기록과 안내 문구를 반환한다."""
    empty = events.head(0)
    a = pd.to_datetime(start, errors="coerce")
    b = pd.to_datetime(end, errors="coerce")
    if pd.isna(a) or pd.isna(b):
        return empty, "날짜를 2026-11-02처럼 적어 주세요", True
    if a > b:
        return empty, "시작일이 종료일보다 늦습니다", True

    selected_zone = None if (zone is None or zone == ALL) else zone
    part = filter_events(
        events,
        start=f"{a:%Y-%m-%d}",
        end=f"{b:%Y-%m-%d}",
        zone=selected_zone,
        kind=INTRUSION_KIND,
    )
    if len(part) == 0:
        return part, "조건에 맞는 기록이 없습니다. 기간이나 조건을 넓혀 보세요", False
    return part, "", False


def find_top_items(table, label_col, suffix=""):
    """건수가 가장 많은 항목을 동점 포함해 문자열로 반환한다."""
    if len(table) == 0 or int(table["건수"].max()) == 0:
        return "-"
    max_count = int(table["건수"].max())
    top_rows = table[table["건수"] == max_count]
    names = " · ".join(f"{val}{suffix}" for val in top_rows[label_col].tolist())
    return f"{names} ({max_count}건)"


def summarize_intrusions(part, start, end, has_date_error=False):
    """요약 4칸(총 침입 건수, 하루 평균, 가장 많은 구역, 가장 많은 시간)을 반환한다."""
    if has_date_error:
        return "-", "-", "-", "-"
    total = len(part)
    if total == 0:
        return "0건", "-", "-", "-"

    a = pd.to_datetime(start)
    b = pd.to_datetime(end)
    base_end = pd.Timestamp("2026-11-13")
    if b > base_end and a <= base_end:
        base_days = (base_end - a).days + 1
        extra_days = int(part[part["시각"] > base_end]["시각"].dt.normalize().nunique())
        days = base_days + extra_days
    else:
        days = (b - a).days + 1
    daily_avg = total / max(1, days)
    top_zone = find_top_items(count_by(part, "구역"), "구역")
    top_hour = find_top_items(count_by_hour(part), "시", suffix="시")
    return f"{total}건", f"{daily_avg:.1f}건", top_zone, top_hour


def make_hour_chart(part):
    """0~23시 시간대별 침범 현황 다크 테마 선 그래프."""
    if len(part) == 0:
        return None
    hour_table = count_by_hour(part)
    fig = px.line(
        hour_table,
        x="시",
        y="건수",
        markers=True,
        title="시간대별 위험구역 침범 현황 (0~23시)",
        template="plotly_dark",
    )
    fig.update_traces(line=dict(color="#38BDF8", width=2.5), marker=dict(size=6, color="#EF4444"))
    fig.update_xaxes(dtick=2, range=[-0.5, 23.5], gridcolor="#1E293B", title="시간(시)")
    fig.update_yaxes(rangemode="tozero", gridcolor="#1E293B", title="건수")
    fig.update_layout(
        height=260,
        paper_bgcolor="#111827",
        plot_bgcolor="#0B1220",
        font=dict(color="#E2E8F0"),
        margin=dict(t=42, b=32, l=40, r=16),
    )
    return fig


def count_by_weekday(part):
    """월~일 요일별 침범 건수를 늘 7줄 표로 반환한다."""
    if len(part) == 0:
        return pd.DataFrame({"요일": WEEKDAY_NAMES, "건수": [0] * 7})
    wd = part.groupby(part["시각"].dt.dayofweek).size().reindex(range(7), fill_value=0)
    return pd.DataFrame({"요일": WEEKDAY_NAMES, "건수": wd.values})


def make_weekday_chart(part):
    """요일별(월~일) 위험구역 침범 현황 다크 테마 막대그래프."""
    if len(part) == 0:
        return None
    wd_table = count_by_weekday(part)
    max_cnt = int(wd_table["건수"].max())
    # 최다 발생 요일은 빨간색으로 강조
    colors = {
        row["요일"]: ("#EF4444" if int(row["건수"]) == max_cnt and max_cnt > 0 else WEEKDAY_COLORS[row["요일"]])
        for _, row in wd_table.iterrows()
    }
    fig = px.bar(
        wd_table,
        x="요일",
        y="건수",
        color="요일",
        color_discrete_map=colors,
        category_orders={"요일": WEEKDAY_NAMES},
        text="건수",
        title="요일별 위험구역 침범 현황 (월~일)",
        template="plotly_dark",
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_yaxes(
        range=[0, max(3, int(max_cnt * 1.25) + 1)],
        gridcolor="#1E293B",
        title="건수",
    )
    fig.update_xaxes(title="요일")
    fig.update_layout(
        height=260,
        showlegend=False,
        paper_bgcolor="#111827",
        plot_bgcolor="#0B1220",
        font=dict(color="#E2E8F0"),
        margin=dict(t=46, b=32, l=40, r=16),
    )
    return fig


def build_stats_outputs(events, start, end, zone=ALL):
    """통계 영역에 필요한 요약 4칸, 안내 문구, 시간대별 선·요일별 막대 차트, 목록 표를 반환한다."""
    part, notice, has_date_error = query_intrusions(events, start, end, zone)
    total_t, avg_t, top_z, top_h = summarize_intrusions(
        part, start, end, has_date_error=has_date_error
    )
    if has_date_error or len(part) == 0:
        empty_table = format_list_view(events.head(0))
        return total_t, avg_t, top_z, top_h, notice, None, None, empty_table

    hour_fig = make_hour_chart(part)
    weekday_fig = make_weekday_chart(part)
    list_df = format_list_view(part)
    info = f"{start} ~ {end} / '위험구역 침범' {len(part)}건 조회 완료"
    return total_t, avg_t, top_z, top_h, info, hour_fig, weekday_fig, list_df


# =====================================================================
# 5. 자동 시험 (사진 5종 + 예외 3종 + 통계 24조합 검산 + 저장/다운로드 확인)
# =====================================================================
def run_core_tests():
    zones, base, camera = load_camera_config(ZONE_CONFIG_PATH)
    events, intrusions, stat_zones = load_intrusion_events(EVENTS_PATH)

    print(f"=== [1] A·B·C·D 확장 데이터셋 9종 및 예외 시험 (야간 자동 보정 포함, 기준 {base[0]}x{base[1]}) ===")
    for label, path, z_name in [
        ("A구역 안전(빈 위험구역)", "data/zone_samples/A_safe_empty_zone.png", "위험구역"),
        ("A구역 침입(좌측 진입)", "data/zone_samples/A_intrusion_left.png", "위험구역"),
        ("B구역 침입(중앙 진입)", "data/zone_samples/B_intrusion_center.png", "위험구역"),
        ("B구역 야간 안전(자동보정)", "data/zone_samples/B_night_safe.png", "위험구역"),
        ("C구역 침입(우측·640)", "data/zone_samples/C_intrusion_right_640.png", "위험구역"),
        ("C구역 침입(2명 동시)", "data/zone_samples/C_intrusion_two_workers.png", "위험구역"),
        ("D구역 안전(전원 부재)", "data/zone_samples/D_safe_all_empty.png", "위험구역"),
        ("D구역 오탐주의(주황설비)", "data/zone_samples/D_recheck_orange_machine.png", "위험구역"),
        ("기존 야간 침입(자동보정)", "data/cctv_night.png", "위험구역"),
    ]:
        img = safe_read_photo(path)
        orig = img.copy()
        res = analyze_cctv(img, z_name, zones, base, camera)
        assert np.array_equal(img, orig), f"{label} 원본 오염!"
        print(f"  [{label}] {res['status']} | 비율 {res['ratio_text']} | {res['size_text']} | 원본보존=True")

    r_none = analyze_cctv(None, "위험구역", zones, base, camera)
    r_ratio = analyze_cctv(np.zeros((180, 320, 3), dtype=np.uint8), "위험구역", zones, base, camera)
    assert r_none["marked"] is None and r_ratio["marked"] is None
    print(f"  [예외-None] {r_none['summary']} | [예외-비율] {r_ratio['status']}")

    # 저장·다운로드 시험
    day_res = analyze_cctv(safe_read_photo("data/cctv_day.png"), "위험구역", zones, base, camera)
    img_path, img_msg = save_result_image(day_res["marked"])
    assert img_path and os.path.isfile(img_path)
    print(f"  [이미지 저장] {img_msg}")

    print("\n=== [2] 과거 '위험구역 침범' 이력 통계 24조합 검산 & CSV 다운로드 시험 ===")
    matched = 0
    empty = 0
    for p_name, (s_day, e_day) in PERIODS.items():
        for z_name in stat_zones:
            part, _, _ = query_intrusions(events, s_day, e_day, z_name)
            _, _, _, _, _, h_fig, z_fig, list_df = build_stats_outputs(events, s_day, e_day, z_name)
            if len(part) == 0:
                assert len(list_df) == 0 and h_fig is None and z_fig is None
                empty += 1
            else:
                list_cnt = len(list_df)
                bar_sum = int(sum(int(sum(t.y)) for t in z_fig.data))
                line_sum = int(sum(int(sum(t.y)) for t in h_fig.data))
                assert list_cnt == bar_sum == line_sum
                matched += 1
    csv_path, csv_msg = export_dataframe_csv(format_list_view(intrusions))
    assert csv_path and os.path.isfile(csv_path)
    print(f"  통계 조합 {matched + empty}개 검산 완료 (일치 {matched} / 0건 {empty}) | {csv_msg}")


if __name__ == "__main__":
    run_core_tests()
