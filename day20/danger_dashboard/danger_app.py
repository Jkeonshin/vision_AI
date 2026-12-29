# 위험구역 침입 감지판 - Gradio 관제 대시보드 (danger_app.py)
# 핵심 로직은 danger_core.py에서 불러오고, 이 파일에는 화면 배치와 이벤트 연결만 둔다.

import os
import cv2
import pandas as pd
import gradio as gr
import danger_core as core

# ============================================================
# 1. 자료읽기 및 초기 설정
# ============================================================
CAMERA_NAME, ZONES, BASE_SIZE = core.load_zones()
ZONE_NAMES = list(ZONES.keys())
EVENTS = core.load_events()
ZONE_INFO = core.load_zone_info()

# 예시 사진 4장 (기존 data 폴더의 실제 파일만 사용)
SAMPLES = [
    os.path.join(core.DATA_DIR, "cctv_day.png"),
    os.path.join(core.DATA_DIR, "cctv_night.png"),
    os.path.join(core.DATA_DIR, "cctv_night_640.png"),
    os.path.join(core.DATA_DIR, "cctv_orange.png"),
]

# 결과 사진 저장 폴더
SAVE_DIR = os.path.join(core.BASE_DIR, "outputs")
os.makedirs(SAVE_DIR, exist_ok=True)

# 통계 영역 기본 조건값
FIRST_DAY = f"{EVENTS['시각'].min():%Y-%m-%d}"
LAST_DAY = f"{EVENTS['시각'].max():%Y-%m-%d}"
EVENT_ZONES = [core.ALL] + sorted(EVENTS["구역"].unique())
PERIODS = {
    "전체": (FIRST_DAY, LAST_DAY),
    "첫째 주": ("2026-11-02", "2026-11-08"),
    "둘째 주": ("2026-11-09", "2026-11-13"),
    "마지막 날": (LAST_DAY, LAST_DAY),
}

# 오른쪽 알림 패널용 최근 '위험구역 침범' 8건 표
RECENT_INTRUSIONS = core.format_list_view(
    core.filter_events(EVENTS, kind=core.INTRUSION_KIND)
)[["시각", "구역", "작업자번호", "신뢰도"]].head(8)

EMPTY_CHECK_LOG = pd.DataFrame(columns=["점검시각", "구역", "판정결과", "비고"])


# ============================================================
# 2. 화면 연결용 콜백 함수
# ============================================================
def run_analyze(photo, brightness, contrast, zone_name):
    """사진과 설정을 받아 핵심 분석 함수를 실행한다."""
    marked, cropped, mask_rgb, status_ko, summary = core.analyze_photo(
        photo, brightness, contrast, zone_name, ZONES, BASE_SIZE
    )
    return marked, cropped, mask_rgb, status_ko, summary


def clear_photo_results():
    """사진이 바뀌거나 지워지면 이전 분석 결과를 비운다."""
    return None, None, None, "대기 중", "", ""


def reset_photo_controls():
    """밝기·대비·구역을 처음 값으로 되돌리고 결과 칸을 비운다."""
    return 0, 1.0, ZONE_NAMES[0], None, None, None, "대기 중", "", "설정을 초기화했습니다."


def apply_night_preset():
    """야간 CCTV 확인에 적합한 권장 보정값(밝기 0, 대비 3.0)을 적용한다."""
    return 0, 3.0


def save_marked_image(marked):
    """분석 결과 사진을 BGR로 변환해 파일로 저장한다."""
    if marked is None:
        return "저장할 결과가 없습니다. 먼저 '침입 분석'을 실행해 주세요."
    out_path = os.path.join(SAVE_DIR, "intrusion_result.png")
    bgr = cv2.cvtColor(marked, cv2.COLOR_RGB2BGR)
    if not cv2.imwrite(out_path, bgr):
        return f"저장에 실패했습니다: {out_path}"
    return f"저장 완료: {out_path}"


def record_check_result(history, zone_name, status_ko, summary):
    """현재 판정 결과를 오늘 점검 기록(gr.State + Dataframe)에 추가한다."""
    if not summary or status_ko in ("대기 중", "비율 불일치", "구역 오류"):
        table = pd.DataFrame(history) if history else EMPTY_CHECK_LOG
        return history, table, "기록할 정상 분석 결과가 없습니다. 먼저 사진을 분석해 주세요."
    first_note = summary.splitlines()[-1].replace("- 권장 조치: ", "")
    updated, table = core.append_check_log(history, zone_name, status_ko, first_note)
    return updated, table, f"오늘 점검 기록에 추가했습니다. (누적 {len(updated)}건)"


def pick_period(period_name):
    """빠른 기간 라디오 선택에 따라 시작일과 종료일을 바꾼다."""
    start_day, end_day = PERIODS[period_name]
    return start_day, end_day


def update_dashboard(start, end, zone, mode):
    """조건에 맞춰 요약 4칸, 안내, 선그래프, 막대그래프, 목록 표를 함께 갱신한다."""
    only_intrusion = mode == "위험구역 침범만"
    part, notice = core.query_intrusion_events(
        EVENTS, start, end, zone, only_intrusion=only_intrusion
    )
    total_s, avg_s, top_z, top_h = core.summarize_stats(part, start, end)
    if notice:
        empty_list = core.format_list_view(EVENTS.head(0))
        return total_s, avg_s, top_z, top_h, notice, None, None, empty_list

    hour_fig = core.make_hour_chart(part)
    zone_fig = core.make_zone_chart(part)
    list_df = core.format_list_view(part)
    ok_msg = f"조회 완료: {start} ~ {end} / 구역: {zone} / 대상: {mode} ({len(part)}건)"
    return total_s, avg_s, top_z, top_h, ok_msg, hour_fig, zone_fig, list_df


def reset_dashboard_filters():
    """통계 조회 조건을 처음 값으로 되돌린다."""
    return "전체", FIRST_DAY, LAST_DAY, core.ALL, "위험구역 침범만"


# ============================================================
# 3. Gradio 관제 대시보드 화면 구성 (배운 부품만 사용)
# ============================================================
with gr.Blocks(title="위험구역 침입 감지판") as demo:
    check_history = gr.State([])

    gr.Markdown(
        f"# 위험구역 침입 감지 관제판 ({CAMERA_NAME})\n"
        "CCTV 사진을 올려 빨간 위험구역(ROI) 침입 여부를 즉시 확인하고, "
        "하단에서 누적 침입 통계(구역별·시간대별)를 함께 조회합니다."
    )

    # ---------- 상단 관제 영역: 3단 배치 (왼쪽 조작 / 가운데 모니터링 / 오른쪽 알림) ----------
    with gr.Row():
        # [왼쪽] 사진 입력 및 보정 조작 패널
        with gr.Column(scale=1):
            gr.Markdown("### 1. CCTV 입력 및 보정")
            photo_in = gr.Image(type="numpy", label="CCTV 사진")
            zone_in = gr.Dropdown(
                choices=ZONE_NAMES,
                value="위험구역",
                label="감시 구역 선택 (zone_config.json)",
            )
            brightness_in = gr.Slider(
                -100, 100, value=0, step=5, label="야간 밝기 보정"
            )
            contrast_in = gr.Slider(
                0.5, 4.0, value=1.0, step=0.1, label="야간 대비 보정 (야간 권장: 3.0)"
            )
            with gr.Row():
                analyze_btn = gr.Button("침입 분석", variant="primary")
                night_btn = gr.Button("야간 추천값(3.0)")
            with gr.Row():
                reset_btn = gr.Button("초기화")
                save_btn = gr.Button("결과 사진 저장")
            record_btn = gr.Button("오늘 점검 이력에 기록")
            gr.Examples(
                examples=[[path] for path in SAMPLES],
                inputs=photo_in,
                label="예시 CCTV 사진 (주간 / 야간 / 640 고해상도 / 주황 설비)",
            )

        # [가운데] 메인 위험구역 모니터링 화면
        with gr.Column(scale=2):
            gr.Markdown("### 2. 위험구역 침입 모니터링")
            status_out = gr.Textbox(
                value="대기 중",
                label="현재 침입 판정 상태",
                interactive=False,
            )
            marked_out = gr.Image(
                type="numpy",
                label="관제 결과 화면 (위험구역 ROI 및 상태 배지)",
            )
            with gr.Row():
                crop_out = gr.Image(
                    type="numpy",
                    label="위험구역 확대 사진 (육안 재확인용)",
                )
                mask_out = gr.Image(
                    type="numpy",
                    label="HSV 조끼 색 감지 영역",
                )
            summary_out = gr.Textbox(
                lines=5,
                label="분석 요약 및 권장 조치",
                interactive=False,
            )
            action_msg_out = gr.Textbox(
                label="저장·기록 안내",
                interactive=False,
            )

        # [오른쪽] 최근 위험구역 침범 알림 및 현장 구역 정보
        with gr.Column(scale=1):
            gr.Markdown("### 3. 침입 알림 및 현장 현황")
            recent_alert_df = gr.Dataframe(
                value=RECENT_INTRUSIONS,
                interactive=False,
                label="최근 위험구역 침범 알림 (events.csv)",
            )
            check_log_df = gr.Dataframe(
                value=EMPTY_CHECK_LOG,
                interactive=False,
                label="오늘 점검 기록",
            )
            zone_info_df = gr.Dataframe(
                value=ZONE_INFO,
                interactive=False,
                label="현장 구역별 작업 현황 (zone_info.csv)",
            )

    # ---------- 하단 누적 통계 대시보드 영역 ----------
    gr.Markdown("---\n### 4. 누적 위험구역 침범 통계 대시보드")
    with gr.Row():
        period_in = gr.Radio(
            choices=list(PERIODS.keys()),
            value="전체",
            label="기간 빠른 선택",
        )
        start_in = gr.DateTime(
            FIRST_DAY, include_time=False, type="string", label="시작일"
        )
        end_in = gr.DateTime(
            LAST_DAY, include_time=False, type="string", label="종료일"
        )
        stat_zone_in = gr.Dropdown(
            choices=EVENT_ZONES, value=core.ALL, label="구역 필터"
        )
        stat_mode_in = gr.Radio(
            choices=["위험구역 침범만", "전체 이벤트"],
            value="위험구역 침범만",
            label="집계 대상",
        )

    with gr.Row():
        search_btn = gr.Button("통계 조회", variant="primary")
        clear_stat_btn = gr.Button("조건 초기화")

    with gr.Row():
        kpi_total = gr.Textbox(label="총 건수", interactive=False)
        kpi_avg = gr.Textbox(label="하루 평균", interactive=False)
        kpi_zone = gr.Textbox(label="가장 많은 구역", interactive=False)
        kpi_hour = gr.Textbox(label="가장 많은 시간", interactive=False)

    stat_notice_out = gr.Textbox(label="조회 안내", interactive=False)

    with gr.Tab("차트 한눈에 (시간대별 · 구역별)"):
        with gr.Row():
            hour_plot_out = gr.Plot(label="시간대별 침입 추이 (0~23시)")
            zone_plot_out = gr.Plot(label="구역별 침입 건수")

    with gr.Tab("침입 상세 목록"):
        stat_list_out = gr.Dataframe(interactive=False, label="조건별 이벤트 목록")

    # ============================================================
    # 4. 이벤트 연결
    # ============================================================
    analyze_inputs = [photo_in, brightness_in, contrast_in, zone_in]
    analyze_outputs = [marked_out, crop_out, mask_out, status_out, summary_out]

    analyze_btn.click(run_analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    brightness_in.release(run_analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    contrast_in.release(run_analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    zone_in.change(run_analyze, inputs=analyze_inputs, outputs=analyze_outputs)

    # 야간 추천값 적용 후 바로 분석까지 이어서 실행
    night_btn.click(
        apply_night_preset, inputs=None, outputs=[brightness_in, contrast_in]
    ).then(run_analyze, inputs=analyze_inputs, outputs=analyze_outputs)

    # 사진이 바뀌거나 지워지면 이전 결과 비우기
    photo_in.change(
        clear_photo_results,
        inputs=None,
        outputs=analyze_outputs + [action_msg_out],
    )

    reset_btn.click(
        reset_photo_controls,
        inputs=None,
        outputs=[brightness_in, contrast_in, zone_in] + analyze_outputs + [action_msg_out],
    )
    save_btn.click(save_marked_image, inputs=marked_out, outputs=action_msg_out)
    record_btn.click(
        record_check_result,
        inputs=[check_history, zone_in, status_out, summary_out],
        outputs=[check_history, check_log_df, action_msg_out],
    )

    # 통계 이벤트 연결
    stat_inputs = [start_in, end_in, stat_zone_in, stat_mode_in]
    stat_outputs = [
        kpi_total,
        kpi_avg,
        kpi_zone,
        kpi_hour,
        stat_notice_out,
        hour_plot_out,
        zone_plot_out,
        stat_list_out,
    ]

    period_in.change(
        pick_period, inputs=period_in, outputs=[start_in, end_in]
    ).then(update_dashboard, inputs=stat_inputs, outputs=stat_outputs)

    gr.on(
        triggers=[search_btn.click, stat_zone_in.change, stat_mode_in.change],
        fn=update_dashboard,
        inputs=stat_inputs,
        outputs=stat_outputs,
    )
    clear_stat_btn.click(
        reset_dashboard_filters,
        inputs=None,
        outputs=[period_in, start_in, end_in, stat_zone_in, stat_mode_in],
    ).then(update_dashboard, inputs=stat_inputs, outputs=stat_outputs)

    # 화면을 처음 열 때 통계 기본값 자동 표시
    demo.load(update_dashboard, inputs=stat_inputs, outputs=stat_outputs)


# ============================================================
# 5. 실행 전 전체 조합 검산 및 서버 실행
# ============================================================
def run_self_check():
    """화면 실행 전 사진 5종과 통계 조합 합계 검산을 수행한다."""
    print("=== 위험구역 침입 감지판 실행 전 자체 시험 ===")
    for path, b_val, c_val in [
        (SAMPLES[0], 0, 1.0),
        (SAMPLES[1], 0, 1.0),
        (SAMPLES[1], 0, 3.0),
        (SAMPLES[2], 0, 3.0),
        (SAMPLES[3], 0, 1.0),
    ]:
        img = core.read_photo(path)
        _, _, _, st, _ = run_analyze(img, b_val, c_val, "위험구역")
        print(f"  {os.path.basename(path)} (대비 {c_val}) → {st}")

    _, _, _, st_empty, msg_empty = run_analyze(None, 0, 1.0, "위험구역")
    print(f"  빈 사진 예외 → {st_empty}: {msg_empty}")

    matched = 0
    zero_count = 0
    for z_name in EVENT_ZONES:
        for mode in ["위험구역 침범만", "전체 이벤트"]:
            _, _, _, _, notice, h_fig, z_fig, lst = update_dashboard(
                FIRST_DAY, LAST_DAY, z_name, mode
            )
            if h_fig is None and z_fig is None and len(lst) == 0:
                zero_count += 1
            else:
                z_sum = int(sum(z_fig.data[0].y)) if len(z_fig.data) == 1 else int(
                    sum(sum(trace.y) for trace in z_fig.data)
                )
                h_sum = int(sum(h_fig.data[0].y))
                if len({len(lst), z_sum, h_sum}) == 1:
                    matched += 1
    print(f"  통계 조합 {len(EVENT_ZONES) * 2}개 검산 → 합계 일치 {matched} / 결과 없음 {zero_count}")


if __name__ == "__main__":
    run_self_check()
    demo.launch()
