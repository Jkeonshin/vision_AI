# 위험구역 침입 대시보드 (danger_app.py)
# 구성: 상단 시각·대형 KPI 4칸 -> 직접 업로드 + 침입 판정·확대 화면 -> 과거/오늘 이력 조회·차트·CSV 다운로드

import os
from datetime import datetime
import pandas as pd
import gradio as gr
import numpy as np

from danger_core import (
    ZONE_CONFIG_PATH,
    EVENTS_PATH,
    PERIODS,
    ALL,
    load_camera_config,
    load_intrusion_events,
    safe_read_photo,
    analyze_cctv,
    append_live_intrusion,
    append_today_log,
    export_dataframe_csv,
    export_dataframe_json,
    build_stats_outputs,
    run_core_tests,
)

# =====================================================================
# [화면 핵심 1] 초기 자료읽기 — 앱 시작 시 기본 '정상' 대기 화면과 과거 통계 54건 준비
# =====================================================================
zones, base, camera = load_camera_config(ZONE_CONFIG_PATH)
zone_names = list(zones.keys())
events, intrusions, stat_zones = load_intrusion_events(EVENTS_PATH)

DEFAULT_ZONE = "위험구역" if "위험구역" in zone_names else zone_names[0]
DEFAULT_SAFE_PHOTO = safe_read_photo("data/zone_samples/A_safe_empty_zone.png")
if DEFAULT_SAFE_PHOTO is None:
    DEFAULT_SAFE_PHOTO = safe_read_photo("data/cctv_day.png")

DEFAULT_PERIOD = "전체"
DEFAULT_START, DEFAULT_END = PERIODS[DEFAULT_PERIOD]

init_res = analyze_cctv(DEFAULT_SAFE_PHOTO, DEFAULT_ZONE, zones, base, camera)
(
    init_total,
    init_avg,
    _,
    init_top_hour,
    _,
    init_hour_fig,
    init_zone_fig,
    init_list_df,
) = build_stats_outputs(events, DEFAULT_START, DEFAULT_END, ALL)

init_hist_csv, _ = export_dataframe_csv(init_list_df, filename="intrusion_history.csv")
init_hist_json, _ = export_dataframe_json(init_list_df, filename="intrusion_history.json")

EMPTY_TODAY_LOG = pd.DataFrame(
    columns=["점검시각", "판정", "조끼비율", "사진정보"]
)


def now_clock_md():
    """우측 상단 현재 시각 표시."""
    return f"### 현재 시각\n# {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}"


def kpi_md(label, value, sub=""):
    """대형 KPI 카드용 Markdown 문구."""
    if sub:
        return f"**{label}**\n# {value}\n{sub}"
    return f"**{label}**\n# {value}"


def status_card_update(status_text, sub_text):
    """[화면 핵심 2] 현재 침입 판정 카드 색 전환 — 정상=초록 / 침범=빨강 / 재확인=주황."""
    if status_text.startswith("침범"):
        color_cls = "kpi-red"
    elif status_text.startswith("정상"):
        color_cls = "kpi-green"
    elif status_text in ("재확인 필요", "야간 보정 필요"):
        color_cls = "kpi-amber"
    else:
        color_cls = "kpi-slate"
    return gr.update(
        value=kpi_md("현재 침입 판정", status_text, sub_text),
        elem_classes=["kpi-card", color_cls],
    )


def summarize_today_intrusions(today_history):
    """[화면 핵심 3] 오늘 업로드한 사진 중 침범 건수와 누적 감지 인원을 상단 '오늘 침입 내역' 카드로 요약."""
    total_checks = len(today_history)
    intrude_cnt = 0
    intrude_people = 0
    for row in today_history:
        st = str(row.get("판정", ""))
        if st.startswith("침범"):
            intrude_cnt += 1
            digits = "".join(ch for ch in st if ch.isdigit())
            intrude_people += int(digits) if digits else 1
    if total_checks == 0:
        return kpi_md("오늘 침입 내역", "0건", "오늘 업로드 기록 없음")
    return kpi_md(
        "오늘 침입 내역",
        f"{intrude_cnt}건",
        f"오늘 점검 {total_checks}건 · 감지 {intrude_people}명",
    )


# =====================================================================
# [화면 핵심 4] 사진 업로드 및 조회 버튼 클릭 시 실행되는 콜백 함수
# =====================================================================
def run_analysis(photo, live_events, today_history, start, end, prev_marked, prev_cropped):
    """
    [이미지 올리면 바로 실행되는 핵심 연결 함수]
    1) 사진 미업로드(None)면 오류 없이 기존 화면 유지
    2) danger_core.analyze_cctv()로 자동 판정 (야간 자동 보정 포함)
    3) 정상·침범 모두 '오늘 점검 이력'에 기록 추가
    4) 침범일 경우 누적 이벤트(LIVE-001...)에도 추가해 KPI·차트·표·CSV/JSON 다운로드 파일까지 즉시 갱신
    """
    if photo is None:
        total_t, avg_t, _, top_h, notice, h_fig, z_fig, list_df = build_stats_outputs(
            live_events, start, end, ALL
        )
        total_sub = f"{start} ~ {end}" if (h_fig is not None) else notice
        today_df = pd.DataFrame(today_history) if today_history else EMPTY_TODAY_LOG
        hist_csv, _ = export_dataframe_csv(list_df, filename="intrusion_history.csv")
        hist_json, _ = export_dataframe_json(list_df, filename="intrusion_history.json")
        today_csv, _ = export_dataframe_csv(today_df, filename="today_check_log.csv")
        today_json, _ = export_dataframe_json(today_df, filename="today_check_log.json")
        return (
            now_clock_md(),
            gr.update(),
            summarize_today_intrusions(today_history),
            kpi_md("총 침입 건수", total_t, total_sub),
            kpi_md("하루 평균", avg_t, f"{start} ~ {end}"),
            kpi_md("가장 많은 시간", top_h, "취약 시간대"),
            prev_marked,
            prev_cropped,
            live_events,
            today_history,
            today_df,
            end,
            h_fig,
            z_fig,
            list_df,
            hist_csv,
            hist_json,
            today_csv,
            today_json,
        )

    res = analyze_cctv(photo, DEFAULT_ZONE, zones, base, camera)
    updated_events = live_events
    updated_history = today_history
    today_df = pd.DataFrame(today_history) if today_history else EMPTY_TODAY_LOG
    new_end = end
    is_intrusion = res["status"].startswith("침범")

    if res["status"] not in ("대기 중", "비율 오류", "구역 오류"):
        updated_history, today_df = append_today_log(
            today_history, res["status"], res["ratio_text"], res["size_text"]
        )
        if is_intrusion:
            updated_events = append_live_intrusion(live_events, res["status"], zone_label="A구역")
            today_str = datetime.now().strftime("%Y-%m-%d")
            end_ts = pd.to_datetime(end, errors="coerce")
            if pd.isna(end_ts) or end_ts < pd.Timestamp(today_str):
                new_end = today_str

    total_t, avg_t, _, top_h, notice, h_fig, z_fig, list_df = build_stats_outputs(
        updated_events, start, new_end, ALL
    )
    hist_csv, _ = export_dataframe_csv(list_df, filename="intrusion_history.csv")
    hist_json, _ = export_dataframe_json(list_df, filename="intrusion_history.json")
    today_csv, _ = export_dataframe_csv(today_df, filename="today_check_log.csv")
    today_json, _ = export_dataframe_json(today_df, filename="today_check_log.json")
    total_sub = f"{start} ~ {new_end}" if (h_fig is not None) else notice
    sub_text = (
        res["summary"].splitlines()[0]
        if res["status"] == "비율 오류"
        else f"{res['zone_text']} · 조끼 {res['ratio_text']}"
    )
    return (
        now_clock_md(),
        status_card_update(res["status"], sub_text),
        summarize_today_intrusions(updated_history),
        kpi_md("총 침입 건수", total_t, total_sub),
        kpi_md("하루 평균", avg_t, f"{start} ~ {new_end}"),
        kpi_md("가장 많은 시간", top_h, "취약 시간대"),
        res["marked"],
        res["cropped"],
        updated_events,
        updated_history,
        today_df,
        new_end,
        h_fig,
        z_fig,
        list_df,
        hist_csv,
        hist_json,
        today_csv,
        today_json,
    )


def reset_photo_panel():
    """직접 업로드 칸을 비우고, 우측 화면은 초기 정상 상태로 되돌린다."""
    return (
        None,
        now_clock_md(),
        status_card_update(
            init_res["status"],
            f"기본 감시 상태 · 조끼 {init_res['ratio_text']}",
        ),
        init_res["marked"],
        init_res["cropped"],
    )


def update_stats(start, end, live_events):
    """시작일·종료일 조건에 맞춰 대형 KPI 카드 3개, 차트 2개, 이력 표, 다운로드 파일을 함께 갱신한다."""
    total_t, avg_t, _, top_h, notice, h_fig, z_fig, list_df = build_stats_outputs(
        live_events, start, end, ALL
    )
    hist_csv, _ = export_dataframe_csv(list_df, filename="intrusion_history.csv")
    hist_json, _ = export_dataframe_json(list_df, filename="intrusion_history.json")
    total_sub = f"{start} ~ {end}" if (h_fig is not None) else notice
    return (
        now_clock_md(),
        kpi_md("총 침입 건수", total_t, total_sub),
        kpi_md("하루 평균", avg_t, f"{start} ~ {end}"),
        kpi_md("가장 많은 시간", top_h, "취약 시간대"),
        h_fig,
        z_fig,
        list_df,
        hist_csv,
        hist_json,
    )


def reset_stats_filters(live_events):
    max_day = f"{live_events['시각'].max():%Y-%m-%d}"
    return DEFAULT_START, max_day


# =====================================================================
# 3. 블랙 관제 테마 & 대형 KPI 카드 스타일
# =====================================================================
BLACK_THEME = gr.themes.Base(
    primary_hue="blue",
    neutral_hue="slate",
).set(
    body_background_fill="#060911",
    body_background_fill_dark="#060911",
    body_text_color="#F1F5F9",
    body_text_color_dark="#F1F5F9",
    block_background_fill="#111827",
    block_background_fill_dark="#111827",
    block_border_color="#1F2937",
    block_border_color_dark="#1F2937",
    block_label_background_fill="#0F172A",
    block_label_background_fill_dark="#0F172A",
    block_label_text_color="#93C5FD",
    block_label_text_color_dark="#93C5FD",
    block_title_text_color="#E2E8F0",
    block_title_text_color_dark="#E2E8F0",
    input_background_fill="#0B1220",
    input_background_fill_dark="#0B1220",
    input_border_color="#334155",
    input_border_color_dark="#334155",
    button_secondary_background_fill="#1E293B",
    button_secondary_background_fill_dark="#1E293B",
    button_secondary_text_color="#E2E8F0",
    button_secondary_text_color_dark="#E2E8F0",
    table_even_background_fill="#0F172A",
    table_even_background_fill_dark="#0F172A",
    table_odd_background_fill="#111827",
    table_odd_background_fill_dark="#111827",
)

DASHBOARD_CSS = """
.kpi-card {
    border-radius: 10px !important;
    padding: 13px 16px !important;
    min-height: 106px !important;
    border: 1px solid #334155 !important;
}
.kpi-card h1 {
    font-size: 1.85rem !important;
    font-weight: 800 !important;
    margin: 4px 0 3px 0 !important;
    line-height: 1.15 !important;
    color: #FFFFFF !important;
}
.kpi-card p {
    margin: 0 !important;
    font-size: 0.83rem !important;
    color: rgba(255, 255, 255, 0.86) !important;
}
.kpi-red     { background: #B91C1C !important; border-color: #EF4444 !important; }
.kpi-green   { background: #15803D !important; border-color: #22C55E !important; }
.kpi-crimson { background: #991B1B !important; border-color: #DC2626 !important; }
.kpi-amber   { background: #B45309 !important; border-color: #F59E0B !important; }
.kpi-blue    { background: #1E3A5F !important; border-color: #38BDF8 !important; }
.kpi-slate   { background: #1E293B !important; border-color: #475569 !important; }
.clock-box {
    text-align: right !important;
    background: #0F172A !important;
    border: 1px solid #1E293B !important;
    border-radius: 8px !important;
    padding: 8px 14px !important;
}
.clock-box h3 { margin: 0 !important; font-size: 0.8rem !important; color: #93C5FD !important; }
.clock-box h1 { margin: 2px 0 0 0 !important; font-size: 1.32rem !important; font-weight: 800 !important; color: #F8FAFC !important; }
.fill-img .image-frame,
.fill-img .image-container {
    width: 100% !important;
    height: 100% !important;
}
.fill-img .image-frame img {
    width: 100% !important;
    height: 100% !important;
    object-fit: contain !important;
}
"""

NO_TRANSLATE_HEAD = '<meta name="google" content="notranslate">'
FORCE_DARK_JS = (
    "() => { "
    "document.documentElement.lang = 'ko'; "
    "document.documentElement.setAttribute('translate', 'no'); "
    "document.body.classList.add('dark'); "
    "}"
)


# =====================================================================
# [화면 핵심 5] 대시보드 UI 배치 (상단 KPI -> 중단 이미지 업로드·확대 -> 하단 차트·이력·다운로드)
# =====================================================================
with gr.Blocks(title="위험구역 침입 대시보드", fill_width=True) as demo:
    # 브라우저 세션 동안 실시간 침범 이력과 오늘 점검 이력을 기억하는 상태 변수
    events_state = gr.State(events)
    today_history_state = gr.State([])

    # [상단 헤더] 대시보드 제목 + 현재 시각
    with gr.Row():
        with gr.Column(scale=3):
            gr.Markdown("# 위험구역 침입 대시보드")
        with gr.Column(scale=1):
            clock_md = gr.Markdown(value=now_clock_md(), elem_classes=["clock-box"])

    # [상단 핵심 지표 5칸] 현재 침입 판정만 상태 색상(초록/빨강) 전환, 나머지 4칸은 회색 통일
    init_live_cls = "kpi-red" if init_res["status"].startswith("침범") else "kpi-green"
    with gr.Row():
        kpi_live_card = gr.Markdown(
            value=kpi_md("현재 침입 판정", init_res["status"], f"기본 감시 상태 · 조끼 {init_res['ratio_text']}"),
            elem_classes=["kpi-card", init_live_cls],
        )
        kpi_today_card = gr.Markdown(
            value=summarize_today_intrusions([]),
            elem_classes=["kpi-card", "kpi-slate"],
        )
        kpi_total_card = gr.Markdown(
            value=kpi_md("총 침입 건수", init_total, f"{DEFAULT_START} ~ {DEFAULT_END}"),
            elem_classes=["kpi-card", "kpi-slate"],
        )
        kpi_avg_card = gr.Markdown(
            value=kpi_md("하루 평균", init_avg, f"{DEFAULT_START} ~ {DEFAULT_END}"),
            elem_classes=["kpi-card", "kpi-slate"],
        )
        kpi_hour_card = gr.Markdown(
            value=kpi_md("가장 많은 시간", init_top_hour, "취약 시간대"),
            elem_classes=["kpi-card", "kpi-slate"],
        )

    # ---------- [중단 핵심] CCTV 이미지 올리는 부문 + 판정 결과·확대 화면 ----------
    gr.Markdown("### 1. CCTV 사진 침입 자동 판정")
    with gr.Row():
        # [이미지 올리는 부문] 파일 직접 업로드 전용(웹캠/클립보드 제거) + 분석/초기화 버튼
        with gr.Column(scale=1):
            photo_in = gr.Image(
                value=None,
                type="numpy",
                sources=["upload"],
                height=165,
                label="CCTV 사진 업로드",
            )
            with gr.Row():
                run_btn = gr.Button("분석", variant="primary")
                reset_btn = gr.Button("초기화")

        # [결과 출력 부문] 전체 침입 판정 결과(빨간 ROI·탐지 박스) + 위험구역 확대 사진(육안 확인용)
        with gr.Column(scale=5):
            with gr.Row():
                marked_out = gr.Image(
                    value=init_res["marked"],
                    type="numpy",
                    interactive=False,
                    height=360,
                    elem_classes=["fill-img"],
                    label="침입 판정 결과 (반투명 ROI · 경고 테두리 · 탐지 박스)",
                )
                cropped_out = gr.Image(
                    value=init_res["cropped"],
                    type="numpy",
                    interactive=False,
                    height=360,
                    elem_classes=["fill-img"],
                    label="위험구역 확대 사진 (육안 재확인용)",
                )

    # ---------- [하단 핵심] 기간 조회 · 시간/요일 차트 · 표 · CSV/JSON 1클릭 다운로드 ----------
    gr.Markdown("### 2. 과거 침입 이력 조회 · 통계 차트 · 다운로드")
    with gr.Row():
        start_date = gr.DateTime(
            DEFAULT_START, include_time=False, type="string", label="시작일"
        )
        end_date = gr.DateTime(
            DEFAULT_END, include_time=False, type="string", label="종료일"
        )
        query_btn = gr.Button("이력 조회", variant="primary")
        reset_stats_btn = gr.Button("초기화")

    with gr.Row():
        hour_plot = gr.Plot(value=init_hour_fig, label="시간대별(0~23시) 침범 추이")
        zone_plot = gr.Plot(value=init_zone_fig, label="요일별(월~일) 침범 건수")

    with gr.Tab("과거 침범 이력 목록 (events.csv)"):
        stat_table = gr.Dataframe(
            value=init_list_df,
            interactive=False,
            max_height=260,
            label="조회된 위험구역 침범 이력",
        )
        # [다운로드 부문] 클릭 한 번으로 즉시 CSV / JSON 내려받기 (gr.DownloadButton)
        with gr.Row():
            csv_down_btn = gr.DownloadButton(
                "CSV 다운로드",
                value=init_hist_csv,
                variant="primary",
            )
            json_down_btn = gr.DownloadButton(
                "JSON 다운로드",
                value=init_hist_json,
            )

    with gr.Tab("오늘 점검 이력 (방금 분석한 기록)"):
        today_log_table = gr.Dataframe(
            value=EMPTY_TODAY_LOG,
            interactive=False,
            max_height=220,
            label="오늘 점검 기록 (정상 · 침범 자동 누적)",
        )
        with gr.Row():
            today_csv_btn = gr.DownloadButton(
                "CSV 다운로드",
                value=None,
                variant="primary",
            )
            today_json_btn = gr.DownloadButton(
                "JSON 다운로드",
                value=None,
            )

    # =================================================================
    # [화면 핵심 6] 이벤트 연결 — 사진을 올리거나 버튼을 누르면 어떤 함수가 돌지 지정
    # =================================================================
    photo_inputs = [
        photo_in,
        events_state,
        today_history_state,
        start_date,
        end_date,
        marked_out,
        cropped_out,
    ]
    photo_outputs = [
        clock_md,
        kpi_live_card,
        kpi_today_card,
        kpi_total_card,
        kpi_avg_card,
        kpi_hour_card,
        marked_out,
        cropped_out,
        events_state,
        today_history_state,
        today_log_table,
        end_date,
        hour_plot,
        zone_plot,
        stat_table,
        csv_down_btn,
        json_down_btn,
        today_csv_btn,
        today_json_btn,
    ]

    gr.on(
        triggers=[run_btn.click, photo_in.change],
        fn=run_analysis,
        inputs=photo_inputs,
        outputs=photo_outputs,
    )
    reset_btn.click(
        reset_photo_panel,
        inputs=None,
        outputs=[photo_in, clock_md, kpi_live_card, marked_out, cropped_out],
    )

    stat_inputs = [start_date, end_date, events_state]
    stat_outputs = [
        clock_md,
        kpi_total_card,
        kpi_avg_card,
        kpi_hour_card,
        hour_plot,
        zone_plot,
        stat_table,
        csv_down_btn,
        json_down_btn,
    ]

    gr.on(
        triggers=[query_btn.click, start_date.change, end_date.change],
        fn=update_stats,
        inputs=stat_inputs,
        outputs=stat_outputs,
    )
    reset_stats_btn.click(
        reset_stats_filters,
        inputs=events_state,
        outputs=[start_date, end_date],
    ).then(update_stats, inputs=stat_inputs, outputs=stat_outputs)


# =====================================================================
# 6. 화면 실행 전 단위 시험 및 실행
# =====================================================================
def run_app_tests():
    print("\n=== [3] 시연용 정상 / 1명 / 2명 / 3명 침입 자동 반영 시험 ===")
    safe_img = safe_read_photo("data/zone_samples/A_safe_empty_zone.png")
    img_2 = safe_read_photo("data/zone_samples/C_intrusion_two_workers.png")
    img_3 = safe_read_photo("data/zone_samples/C_intrusion_three_workers.png")

    r_safe = run_analysis(safe_img, events, [], DEFAULT_START, DEFAULT_END, init_res["marked"], init_res["cropped"])
    assert r_safe[1]["elem_classes"] == ["kpi-card", "kpi-green"] and len(r_safe[14]) == 54
    print(f"  [정상] 카드=녹색 | 오늘침입={r_safe[2].splitlines()[1]} | 오늘이력={len(r_safe[9])}건 | 총침범={len(r_safe[14])}건")

    r_two = run_analysis(img_2, r_safe[8], r_safe[9], DEFAULT_START, r_safe[11], r_safe[6], r_safe[7])
    assert r_two[1]["elem_classes"] == ["kpi-card", "kpi-red"] and len(r_two[14]) == 55
    print(f"  [침범 2명] 카드=빨강({r_two[1]['value'].splitlines()[1]}) | 오늘침입={r_two[2].splitlines()[1]} | 오늘이력={len(r_two[9])}건 | 총침범={len(r_two[14])}건")

    r_three = run_analysis(img_3, r_two[8], r_two[9], DEFAULT_START, r_two[11], r_two[6], r_two[7])
    assert r_three[1]["elem_classes"] == ["kpi-card", "kpi-red"] and len(r_three[14]) == 56
    print(f"  [침범 3명] 카드=빨강({r_three[1]['value'].splitlines()[1]}) | 오늘침입={r_three[2].splitlines()[1]} ({r_three[2].splitlines()[2]}) | 총침범={len(r_three[14])}건")

    wrong = run_analysis(np.zeros((180, 320, 3), dtype=np.uint8), events, [], DEFAULT_START, DEFAULT_END, init_res["marked"], init_res["cropped"])
    print(f"  [예외 320x180] 카드={wrong[1]['value'].splitlines()[1]} ({wrong[1]['value'].splitlines()[2]})")
    print("===========================================================")


if __name__ == "__main__":
    run_core_tests()
    run_app_tests()
    demo.launch(
        theme=BLACK_THEME,
        css=DASHBOARD_CSS,
        js=FORCE_DARK_JS,
        head=NO_TRANSLATE_HEAD,
        share=True,
    )
