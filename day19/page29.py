import cv2
import numpy as np
import gradio as gr
# 주어진 데이터 (야간 사진과 시험할 설정 : 밝기, 대비)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
settings = [(0, 1.0), (90, 1.0), (0, 3.0), (60, 4.0)]
def compare(image, brightness, contrast):
    if image is None:
        return None, "사진을 먼저 올려 주세요"
    result = np.clip(image.astype(float) * contrast + brightness, 0, 255).astype(np.uint8)
    cut = ((result == 0) | (result == 255)).mean() * 100       # 끝에 닿은 값의 비율
    return result, f"평균 {result.mean():.0f}, 밝기 차이 {result.std():.0f}, 잘린 값 {cut:.1f}%"

def reset():                                           # 슬라이더 두 개, 결과, 설명
    return 0, 1.0, None, ""
with gr.Blocks(title="밝기와 대비") as demo:
    gr.Markdown("# 밝기·대비 비교")
    with gr.Row():
        photo, output = gr.Image(label="원본"), gr.Image(label="결과")
    with gr.Row():
        bright = gr.Slider(-100, 100, value=0, step=5, label="밝기 (더하기)")
        contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비 (곱하기)")
    with gr.Row():
        button, clear = gr.Button("적용", variant="primary"), gr.Button("처음 값으로")
    message = gr.Textbox(label="설명")
    inputs, outputs = [photo, bright, contrast], [output, message]
    button.click(compare, inputs, outputs)
    bright.release(compare, inputs, outputs)           # 슬라이더 두 개도 같은 함수
    contrast.release(compare, inputs, outputs)
    clear.click(reset, None, [bright, contrast, output, message])
night = read_rgb("data/cctv_night.png")
for b, c in settings:
    print(f"밝기 {b:3} 대비 {c}: {compare(night, b, c)[1]}")
print("정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.")
demo.launch()