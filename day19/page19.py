import numpy as np
import gradio as gr
 
def brighten(image, value):
    if image is None:                            # 사진이 없으면 None이 온다
        return None, "사진을 먼저 올려 주세요"   # 결과 사진을 비우고 이유를 알린다
    result = np.clip(image.astype(int) + int(value), 0, 255).astype(np.uint8)
    return result, f"평균 밝기 {image.mean():.0f} → {result.mean():.0f}"
 
with gr.Blocks(title="밝기 보정") as demo:
    photo = gr.Image(label="원본 사진")
    level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
    button = gr.Button("적용", variant="primary")
    output = gr.Image(label="결과 사진")
    message = gr.Textbox(label="안내")
    button.click(brighten, [photo, level], [output, message])         # 출력 두 개
 
gray = np.full((2, 2, 3), 100, np.uint8)         # 밝기 100인 작은 사진
print("사진 있음:", brighten(gray, 30)[1])
print("사진 없음:", brighten(None, 30))
demo.launch()