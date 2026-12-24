
import os
import cv2
import gradio as gr
# 주어진 데이터 (예시 사진, 구역 설정 파일, 저장 폴더)
SAMPLES = ["data/cctv_day.png", "data/cctv_night.png"]
CONFIG = "data/zone_config.json"
FOLDER = os.path.join("safety_note", "day18")
os.makedirs(FOLDER, exist_ok=True)
from photo_tools import read_photo, adjust, load_zones, fit_zone, draw_zone
zones, base = load_zones(CONFIG)
def analyze(image, brightness, contrast, name):
    if image is None:
        return None, None, "사진을 먼저 올려 주세요"
    bright = adjust(image, brightness, contrast)       # 언제나 원본에서 시작
    view, part = draw_zone(bright, fit_zone(zones[name], base, image))
    lines = [f"사진 {image.shape[1]}x{image.shape[0]}, 평균 밝기 {image.mean():.0f} → {bright.mean():.0f}",
             f"{name} {part.shape[1]}x{part.shape[0]}, 구역 밝기 {part.mean():.0f}",
             "보기 어려운 어두운 사진입니다" if bright.mean() < 80 else "밝기가 충분합니다"]
    return view, part, "\n".join(lines)
def clear():                                           # 이전 결과 비우기
    return None, None, ""
def save(view):
    if view is None:
        return "저장할 결과가 없습니다. 먼저 분석해 주세요"
    path = os.path.join(FOLDER, "result.png")
    done = cv2.imwrite(path, cv2.cvtColor(view, cv2.COLOR_RGB2BGR))          # 저장은 BGR로
    return "저장: result.png" if done else "저장하지 못했습니다"

with gr.Blocks(title="사진 분석") as demo:
    gr.Markdown("# 작업장 사진 분석")
    with gr.Row():
        with gr.Column(scale=1):                       # 왼쪽 : 입력
            photo = gr.Image(label="사진")
            gr.Examples([[p] for p in SAMPLES], inputs=photo, label="예시 사진")
            level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
            contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")
            zone = gr.Dropdown(list(zones), value="위험구역", label="구역")
            button = gr.Button("분석하기", variant="primary")
        with gr.Column(scale=2):                       # 오른쪽 : 결과
            view = gr.Image(label="결과 사진", interactive=False)     # 보여 주기만 하는 칸
            part = gr.Image(label="구역 사진")
            message = gr.Textbox(label="설명", lines=3)
            keep = gr.Button("결과 저장")
    inputs, outputs = [photo, level, contrast, zone], [view, part, message]
    button.click(analyze, inputs, outputs)
    level.release(analyze, inputs, outputs)
    contrast.release(analyze, inputs, outputs)
    zone.change(analyze, inputs, outputs)
    photo.change(clear, None, outputs)                 # 새 사진이면 비운다
    keep.click(save, view, message)
if __name__ == "__main__":
    for path, b, c in [(SAMPLES[0], 0, 1.0), (SAMPLES[1], 0, 1.0), (SAMPLES[1], 20, 2.5)]:
        print(f"[{path} / 밝기 {b} / 대비 {c}]")
        print(analyze(read_photo(path), b, c, "위험구역")[2])
    print("사진 없음:", analyze(None, 0, 1.0, "위험구역")[2])
    print(save(None))
    demo.launch()