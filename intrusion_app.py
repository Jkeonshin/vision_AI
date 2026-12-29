# 위험구역 침입 감지판 - Gradio 웹 화면
# 구현 순서: 1. 자료읽기 -> 2. 핵심기능 연결 -> 3. 화면 붙이기 -> 4. 예외 처리 -> 5. 시험하기

import os
import gradio as gr
import numpy as np

from intrusion_tools import (
    CONFIG,
    read_photo,
    load_zones,
    check_ratio,
    adjust,
    fit_zone,
    draw_zone,
    check_intrusion,
)

# 1. 자료읽기 (설정 및 예시 사진 4장)
SAMPLES = [
    "data/cctv_day.png",
    "data/cctv_night.png",
    "data/cctv_night_640.png",
    "data/cctv_orange.png",
]
zones, base, camera = load_zones(CONFIG)
zone_names = list(zones.keys())


# 2 & 4. 핵심 분석 및 예외 처리 함수
def analyze(photo, brightness, contrast, zone_name):
    """CCTV 사진을 보정한 뒤 선택한 구역의 침입 여부를 분석한다."""
    # 예외 1: 사진이 비어 있는 경우
    if photo is None:
        return None, None, "사진을 먼저 올려 주세요"

    # 예외 2: 가로세로 비율이 base_size(320x240)와 다른 경우
    height, width = photo.shape[:2]
    if not check_ratio(photo, base):
        return (
            None,
            None,
            f"사진 비율이 기준({base[0]}x{base[1]}, 4:3)과 다릅니다. "
            f"(입력: {width}x{height}) 기준과 같은 비율의 CCTV 사진을 올려 주세요.",
        )

    # 원본 사진은 유지하고 보정본에서 구역 표시 및 침입 판정 수행
    adjusted = adjust(photo, brightness, contrast)
    box = fit_zone(zones[zone_name], base, photo)
    marked, cropped = draw_zone(adjusted, box)
    ratio, status = check_intrusion(cropped)

    zone_w = box[2] - box[0]
    zone_h = box[3] - box[1]
    summary = (
        f"[판정] {status}\n"
        f"[카메라/구역] {camera} / {zone_name} ({zone_w}x{zone_h})\n"
        f"[조끼 색 비율] {ratio:.2f}%\n"
        f"[사진 정보] {width}x{height} | 평균 밝기 {photo.mean():.0f} -> {adjusted.mean():.0f} "
        f"(밝기 {brightness:+g}, 대비 {contrast:.1f})"
    )
    return marked, cropped, summary


def clear_results():
    """예외 3: 사진이 바뀌면 이전 분석 결과를 비운다."""
    return None, None, ""


# 3. 화면 붙이기 (gr.Blocks 좌우 배치)
with gr.Blocks(title="위험구역 침입 감지판") as demo:
    gr.Markdown(
        f"# 위험구역 침입 감지판 ({camera})\n"
        "CCTV 사진을 올리고 야간 밝기·대비와 구역을 선택한 뒤 **분석** 버튼을 눌러 주세요."
    )
    with gr.Row():
        with gr.Column():
            photo = gr.Image(type="numpy", label="CCTV 사진")
            brightness = gr.Slider(-100, 100, value=0, step=1, label="야간 밝기")
            contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")
            zone = gr.Dropdown(zone_names, value="위험구역", label="확인할 구역")
            analyze_button = gr.Button("분석", variant="primary")
            gr.Examples(
                examples=[[path] for path in SAMPLES if os.path.exists(path)],
                inputs=photo,
                label="예시 CCTV 사진 (4장)",
            )
        with gr.Column():
            result_image = gr.Image(type="numpy", label="빨간 ROI 결과 사진")
            cropped_image = gr.Image(type="numpy", label="구역 확대 사진")
            summary_box = gr.Textbox(label="침입 판정 및 요약", lines=5)

    analyze_inputs = [photo, brightness, contrast, zone]
    analyze_outputs = [result_image, cropped_image, summary_box]

    analyze_button.click(analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    brightness.release(analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    contrast.release(analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    zone.change(analyze, inputs=analyze_inputs, outputs=analyze_outputs)
    photo.change(clear_results, inputs=None, outputs=analyze_outputs)


# 5. 화면 실행 전 함수 단위 시험 출력
def run_unit_tests():
    print("=== intrusion_app 함수 단위 시험 ===")
    test_cases = [
        ("주간(위험구역)", "data/cctv_day.png", 0, 1.0, "위험구역"),
        ("주간(통로)", "data/cctv_day.png", 0, 1.0, "통로"),
        ("야간 보정 전", "data/cctv_night.png", 0, 1.0, "위험구역"),
        ("야간 보정 후", "data/cctv_night.png", 0, 3.0, "위험구역"),
        ("640 야간 보정 후", "data/cctv_night_640.png", 0, 3.0, "위험구역"),
        ("주황 설비", "data/cctv_orange.png", 0, 1.0, "위험구역"),
    ]
    for label, path, b, c, z in test_cases:
        img = read_photo(path)
        marked, cropped, msg = analyze(img, b, c, z)
        first_line = msg.splitlines()[0]
        print(f"[{label}] {path} (밝기 {b}, 대비 {c}) -> {first_line}")
        for line in msg.splitlines()[1:]:
            print(f"  {line}")

    # 예외 시험: None 입력
    r_marked, r_crop, r_msg = analyze(None, 0, 1.0, "위험구역")
    print(f"[예외-None] marked={r_marked}, cropped={r_crop}, msg={r_msg}")

    # 예외 시험: 320x180 비율 불일치 입력
    wrong_ratio = np.zeros((180, 320, 3), dtype=np.uint8)
    w_marked, w_crop, w_msg = analyze(wrong_ratio, 0, 1.0, "위험구역")
    print(f"[예외-320x180] marked={w_marked}, cropped={w_crop}, msg={w_msg}")

    # 예외 시험: 사진 변경 시 결과 비우기
    print(f"[예외-사진변경초기화] clear_results() -> {clear_results()}")
    print("====================================")


if __name__ == "__main__":
    run_unit_tests()
    demo.launch()
