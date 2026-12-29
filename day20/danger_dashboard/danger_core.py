# 위험구역 침입 감지판 - 핵심 기능 및 통계 모듈 (danger_core.py)
# 사용 기술: os, json, datetime, cv2, numpy, pandas, plotly.express (수업 학습 범위 한정)

import os
import json
from datetime import datetime
import cv2
import numpy as np
import pandas as pd
import plotly.express as px

# 기본 경로 설정 (어느 폴더에서 실행해도 data 폴더를 찾도록 처리)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
if not os.path.isdir(DATA_DIR):
    DATA_DIR = os.path.join(BASE_DIR, "data")

CONFIG_PATH = os.path.join(DATA_DIR, "zone_config.json")
EVENTS_PATH = os.path.join(DATA_DIR, "events.csv")
ZONE_INFO_PATH = os.path.join(DATA_DIR, "zone_info.csv")

# 안전조끼 주황색 HSV 범위 (day14, day15 실습 기준)
VEST_LOWER = np.array([5, 120, 120], dtype=np.uint8)
VEST_UPPER = np.array([20, 255, 255], dtype=np.uint8)

# 구역별 고정 색상 (day19_2 실습 기준)
ZONE_COLORS = {
    "A구역": "#5B75F5",
    "B구역": "#F2992E",
    "C구역": "#2E9E7A",
    "출입구": "#C65BCF",
    "구역 미상": "#8A91A3",
}

ALL = "전체"
INTRUSION_KIND = "위험구역 침범"


# ============================================================
# 1. 자료읽기 함수
# ============================================================
def read_photo(path):
    """사진 파일을 RGB 배열로 읽는다. 파일이 없으면 None 반환."""
    image = cv2.imread(path)
    if image is None:
        return None
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def load_zones(path=CONFIG_PATH):
    """zone_config.json에서 카메라 이름, 구역 좌표, 기준 크기를 읽는다."""
    with open(path, encoding="utf-8") as file:
        config = json.load(file)
    return config["camera"], config["zones"], config["base_size"]


def load_events(path=EVENTS_PATH):
    """events.csv를 읽어 날짜·작업자번호 자료형을 정리해 반환한다."""
    df = pd.read_csv(
        path,
        encoding="utf-8-sig",
        dtype={"작업자번호": str},
        parse_dates=["시각"],
    )
    df["구역"] = df["구역"].fillna("구역 미상")
    df["유형"] = df["유형"].fillna("유형 미상")
    return df


def load_zone_info(path=ZONE_INFO_PATH):
    """zone_info.csv에서 구역별 작업 종류와 인원 표를 읽는다."""
    if not os.path.isfile(path):
        return pd.DataFrame(columns=["구역", "작업", "인원"])
    return pd.read_csv(path, encoding="utf-8-sig")


# ============================================================
# 2. 사진 보정 · ROI 스케일링 · 위험구역 침입 판정 (핵심기능)
# ============================================================
def adjust(image, brightness, contrast):
    """원본을 보존한 채 대비를 곱하고 밝기를 더한 뒤 0~255로 자른다."""
    if image is None:
        return None
    changed = image.astype(np.float32) * float(contrast) + float(brightness)
    return np.clip(changed, 0, 255).astype(np.uint8)


def fit_zone_checked(box, base, image):
    """
    사진 크기에 맞춰 구역 좌표를 변환한다.
    기준(base)과 가로세로 비율이 다르면 (None, 오류 문구)를 반환한다.
    """
    height, width = image.shape[:2]
    scale_x = width / base[0]
    scale_y = height / base[1]
    if abs(scale_x - scale_y) > 0.02:
        return None, f"기준({base[0]}x{base[1]})과 가로세로 비율이 다른 사진입니다: {width}x{height}"
    x1, y1, x2, y2 = box
    fitted = (
        round(x1 * scale_x),
        round(y1 * scale_y),
        round(x2 * scale_x),
        round(y2 * scale_y),
    )
    return fitted, ""


def vest_ratio_in_crop(cropped_rgb):
    """
    잘라낸 구역(RGB)에서 안전조끼 색상(HSV) 비율(%)과 정제된 마스크를 구한다.
    Gradio 이미지는 RGB이므로 COLOR_RGB2HSV를 사용한다.
    """
    hsv = cv2.cvtColor(cropped_rgb, cv2.COLOR_RGB2HSV)
    color_mask = cv2.inRange(hsv, VEST_LOWER, VEST_UPPER)
    kernel = np.ones((3, 3), dtype=np.uint8)
    cleaned = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, kernel)
    vest_pixels = cv2.countNonZero(cleaned)
    total_pixels = cleaned.size
    if total_pixels == 0:
        return 0.0, cleaned
    ratio = vest_pixels / total_pixels * 100
    return ratio, cleaned


def judge_intrusion(zone_name, ratio, avg_brightness):
    """
    구역 이름, 조끼 색 비율(%), 보정 후 평균 밝기를 바탕으로 침입 상태를 판정한다.
    반환: (한글 상태, 영문 배지, 테두리 RGB 색, 권장 조치 문구)
    """
    if avg_brightness < 75:
        return (
            "어두움 (야간 보정 필요)",
            "DARK: ADJUST",
            (255, 190, 0),
            "야간·저조도 화면입니다. 대비를 2.5~3.0으로 올려 다시 확인해 주세요.",
        )

    if zone_name == "위험구역":
        if ratio >= 5.5:
            return (
                "재확인 필요 (유사색 오탐 가능)",
                "CHECK: VERIFY",
                (255, 145, 0),
                "주황색 비율이 높아 설비 덮개 등 유사색 오탐 가능성이 있습니다. 구역 확대 사진을 육안으로 확인하세요.",
            )
        if ratio >= 2.0:
            return (
                "침입 경고 (작업자 진입 감지)",
                "ALERT: INTRUSION",
                (255, 40, 40),
                "위험구역 내 작업자(안전조끼) 진입이 감지되었습니다. 즉시 작업 중단 및 대피 안내가 필요합니다.",
            )
        return (
            "안전 (침입 없음)",
            "SAFE",
            (40, 200, 90),
            "위험구역 내 침입 징후가 감지되지 않았습니다.",
        )

    # '통로' 등 일반 구역 선택 시
    if ratio >= 2.0:
        return (
            "통행 감지 (정상 구역)",
            "PASSAGE: WORKER",
            (55, 150, 255),
            f"'{zone_name}' 구역에서 작업자 통행이 감지되었습니다. (허용 통행 구역)",
        )
    return (
        "안전 (통행 없음)",
        "SAFE",
        (40, 200, 90),
        f"'{zone_name}' 구역이 비어 있습니다.",
    )


def analyze_photo(photo, brightness, contrast, zone_name, zones, base):
    """
    CCTV 사진 1장을 분석해 결과 사진, 구역 확대 사진, HSV 마스크, 상태 배너, 요약 설명을 반환한다.
    예외(사진 없음, 비율 불일치) 시 오류 없이 안내 문구를 반환한다.
    """
    if photo is None:
        return None, None, None, "대기 중", "사진을 먼저 올려 주세요."

    if zone_name not in zones:
        return None, None, None, "구역 오류", f"설정 파일에 '{zone_name}' 구역이 없습니다."

    fitted_box, err = fit_zone_checked(zones[zone_name], base, photo)
    if fitted_box is None:
        return None, None, None, "비율 불일치", err

    adjusted = adjust(photo, brightness, contrast)
    x1, y1, x2, y2 = fitted_box
    cropped = adjusted[y1:y2, x1:x2].copy()
    if cropped.size == 0:
        return None, None, None, "구역 오류", "선택한 구역의 넓이가 0입니다."

    ratio, mask = vest_ratio_in_crop(cropped)
    avg_before = float(photo.mean())
    avg_after = float(adjusted.mean())
    zone_bright = float(cropped.mean())

    status_ko, badge_en, border_rgb, action_note = judge_intrusion(
        zone_name, ratio, avg_after
    )

    # 결과 이미지 생성 (항상 복사본에 그려 원본 보존)
    marked = adjusted.copy()
    height, width = marked.shape[:2]
    thickness = max(2, width // 160)
    cv2.rectangle(marked, (x1, y1), (x2, y2), border_rgb, thickness)

    # 좌측 상단 영문 상태 배지 표시 (OpenCV putText 깨짐 방지)
    font_scale = max(0.48, width / 640 * 0.75)
    pad = max(6, width // 50)
    label_text = f"{badge_en} ({ratio:.1f}%)"
    (tw, th), _ = cv2.getTextSize(
        label_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, 2
    )
    cv2.rectangle(marked, (pad, pad), (pad + tw + 14, pad + th + 14), border_rgb, -1)
    cv2.putText(
        marked,
        label_text,
        (pad + 7, pad + th + 6),
        cv2.FONT_HERSHEY_SIMPLEX,
        font_scale,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # HSV 마스크를 3채널 RGB로 변환해 화면에 표시
    mask_rgb = cv2.cvtColor(mask, cv2.COLOR_GRAY2RGB)

    summary = (
        f"[판정] {status_ko}\n"
        f"- 사진 크기: {width}x{height} / 평균 밝기: {avg_before:.0f} → {avg_after:.0f}\n"
        f"- 선택 구역: {zone_name} ({x2 - x1}x{y2 - y1}, 구역 밝기 {zone_bright:.0f})\n"
        f"- 조끼 색 검출 비율: {ratio:.1f}%\n"
        f"- 권장 조치: {action_note}"
    )
    return marked, cropped, mask_rgb, status_ko, summary


def append_check_log(history, zone_name, status_ko, ratio_text):
    """방금 분석한 결과를 오늘 점검 기록 리스트에 맨 위로 추가한다."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_row = {
        "점검시각": now_str,
        "구역": zone_name,
        "판정결과": status_ko,
        "비고": ratio_text,
    }
    updated = [new_row] + list(history)
    return updated, pd.DataFrame(updated)


# ============================================================
# 3. 누적 '위험구역 침범' 이벤트 조회 · 집계 · 시각화 · 검산
# ============================================================
def filter_events(df, start=None, end=None, zone=None, kind=None):
    """기간·구역·유형 조건에 맞는 행만 골라 반환한다."""
    part = df
    if start is not None:
        part = part[part["시각"] >= pd.Timestamp(start)]
    if end is not None:
        part = part[part["시각"] < pd.Timestamp(end) + pd.Timedelta(days=1)]
    if zone is not None:
        part = part[part["구역"] == zone]
    if kind is not None:
        part = part[part["유형"] == kind]
    return part


def count_by(df, column):
    """지정 열의 건수를 많은 순서대로 집계한다."""
    if len(df) == 0:
        return pd.DataFrame(columns=[column, "건수"])
    table = df.groupby(column).size().reset_index(name="건수")
    return table.sort_values("건수", ascending=False)


def count_by_hour(df):
    """0~23시 시간대별 건수를 늘 24줄 표로 반환한다."""
    if len(df) == 0:
        return pd.DataFrame({"시": list(range(24)), "건수": [0] * 24})
    hour = df.groupby(df["시각"].dt.hour).size().reindex(range(24), fill_value=0)
    return pd.DataFrame({"시": hour.index, "건수": hour.values})


def query_intrusion_events(events, start, end, zone, only_intrusion=True):
    """
    날짜·구역 조건을 검증하고 필터링된 표와 안내 문구를 반환한다.
    문제가 없으면 안내 문구는 빈 문자열("").
    """
    a = pd.to_datetime(start, errors="coerce")
    b = pd.to_datetime(end, errors="coerce")
    if pd.isna(a) or pd.isna(b):
        return events.head(0), "날짜를 2026-11-02처럼 적어 주세요."
    if a > b:
        return events.head(0), "시작일이 종료일보다 늦습니다."

    selected_zone = None if zone == ALL else zone
    selected_kind = INTRUSION_KIND if only_intrusion else None
    part = filter_events(events, a, b, selected_zone, selected_kind)

    if len(part) == 0:
        return part, "조건에 맞는 기록이 없습니다. 기간이나 구역 조건을 넓혀 보세요."
    return part, ""


def format_list_view(part):
    """화면에 보여 줄 목록 표를 최근 순·분 단위·'확인 안 됨'으로 다듬는다."""
    cols = ["이벤트ID", "시각", "구역", "유형", "작업자번호", "신뢰도"]
    if len(part) == 0:
        return pd.DataFrame(columns=cols)
    view = part[cols].copy()
    view = view.sort_values("시각", ascending=False)
    view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")
    view["작업자번호"] = view["작업자번호"].fillna("확인 안 됨")
    view["신뢰도"] = view["신뢰도"].fillna(0).round(2)
    return view


def top_labels(table, label_col):
    """집계표에서 최댓값(동점 포함) 항목을 문자열로 반환한다."""
    if len(table) == 0 or int(table["건수"].max()) == 0:
        return "-"
    top_val = int(table["건수"].max())
    leaders = table[table["건수"] == top_val][label_col].astype(str).tolist()
    return f"{' · '.join(leaders)} ({top_val}건)"


def summarize_stats(part, start, end):
    """요약 4칸(총 건수, 하루 평균, 가장 많은 구역, 가장 많은 시간)을 반환한다."""
    a = pd.to_datetime(start, errors="coerce")
    b = pd.to_datetime(end, errors="coerce")
    if pd.isna(a) or pd.isna(b) or a > b:
        return "-", "-", "-", "-"
    if len(part) == 0:
        return "0건", "-", "-", "-"

    days = (b - a).days + 1
    avg_per_day = len(part) / days
    z_table = count_by(part, "구역")
    h_table = count_by_hour(part)
    top_zone = top_labels(z_table, "구역")
    h_table_label = h_table.copy()
    h_table_label["시"] = h_table_label["시"].astype(str) + "시"
    top_hour = top_labels(h_table_label, "시")
    return f"{len(part)}건", f"{avg_per_day:.1f}건", top_zone, top_hour


def make_zone_chart(part):
    """구역별 침입 건수 막대그래프를 만든다."""
    if len(part) == 0:
        return None
    table = count_by(part, "구역")
    fig = px.bar(
        table,
        x="구역",
        y="건수",
        color="구역",
        text="건수",
        color_discrete_map=ZONE_COLORS,
        title="구역별 위험구역 침입 건수",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, margin=dict(t=45, b=30, l=30, r=20))
    return fig


def make_hour_chart(part):
    """0~23시 시간대별 침입 건수 선그래프를 만든다."""
    if len(part) == 0:
        return None
    table = count_by_hour(part)
    fig = px.line(
        table,
        x="시",
        y="건수",
        markers=True,
        title="시간대별 위험구역 침입 추이 (0~23시)",
    )
    fig.update_xaxes(dtick=2, title="시간(시)")
    fig.update_yaxes(rangemode="tozero", title="건수")
    fig.update_layout(margin=dict(t=45, b=30, l=30, r=20))
    return fig


# ============================================================
# 5. 시험하기 (화면 실행 전 함수 단위 자동 검증)
# ============================================================
if __name__ == "__main__":
    print("=== [1] 사진 침입 감지 자동 시험 ===")
    camera, zones, base = load_zones(CONFIG_PATH)
    print(f"카메라: {camera}, 기준 크기: {base}, 구역 목록: {list(zones.keys())}")

    photo_tests = [
        ("주간 기본", os.path.join(DATA_DIR, "cctv_day.png"), 0, 1.0, "위험구역"),
        ("주간 통로", os.path.join(DATA_DIR, "cctv_day.png"), 0, 1.0, "통로"),
        ("야간 보정 전", os.path.join(DATA_DIR, "cctv_night.png"), 0, 1.0, "위험구역"),
        ("야간 보정 후", os.path.join(DATA_DIR, "cctv_night.png"), 0, 3.0, "위험구역"),
        ("640 고해상도", os.path.join(DATA_DIR, "cctv_night_640.png"), 0, 3.0, "위험구역"),
        ("주황 설비 오탐", os.path.join(DATA_DIR, "cctv_orange.png"), 0, 1.0, "위험구역"),
    ]

    for label, path, b_val, c_val, z_name in photo_tests:
        img = read_photo(path)
        before_copy = img.copy()
        marked, crop, mask_rgb, status_ko, summary = analyze_photo(
            img, b_val, c_val, z_name, zones, base
        )
        unchanged = np.array_equal(img, before_copy)
        print(f"[{label}] 상태: {status_ko} / 원본보존: {unchanged}")

    # 예외 시험: 사진 None & 비율 불일치 (320x180)
    _, _, _, st_none, msg_none = analyze_photo(None, 0, 1.0, "위험구역", zones, base)
    wrong_ratio_img = np.zeros((180, 320, 3), dtype=np.uint8)
    _, _, _, st_ratio, msg_ratio = analyze_photo(
        wrong_ratio_img, 0, 1.0, "위험구역", zones, base
    )
    print(f"[예외-사진없음] {st_none} → {msg_none}")
    print(f"[예외-비율다름] {st_ratio} → {msg_ratio}")

    print("\n=== [2] 누적 '위험구역 침범' 통계 및 합계 검산 시험 ===")
    events = load_events(EVENTS_PATH)
    stat_tests = [
        ("전체 침범", "2026-11-02", "2026-11-13", ALL),
        ("첫째 주 A구역", "2026-11-02", "2026-11-06", "A구역"),
        ("주말 0건", "2026-11-07", "2026-11-08", ALL),
        ("날짜 거꾸로", "2026-11-13", "2026-11-02", ALL),
        ("잘못된 날짜", "2026-13-40", "2026-11-06", ALL),
    ]
    for label, s_day, e_day, z_name in stat_tests:
        part, notice = query_intrusion_events(events, s_day, e_day, z_name, only_intrusion=True)
        total_s, avg_s, top_z, top_h = summarize_stats(part, s_day, e_day)
        if notice:
            print(f"[{label}] 안내: {notice} (요약: {total_s})")
        else:
            z_sum = int(count_by(part, "구역")["건수"].sum())
            h_sum = int(count_by_hour(part)["건수"].sum())
            matched = len({len(part), z_sum, h_sum}) == 1
            print(
                f"[{label}] {total_s} / 일평균 {avg_s} / 최다구역 {top_z} / 최다시간 {top_h} "
                f"/ 합계검산([목록,구역,시간]={len(part)},{z_sum},{h_sum}): {matched}"
            )
