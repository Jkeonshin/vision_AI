import numpy as np
import gradio as gr
 
def brighten(image, value):                      # 사진, 밝기 값
    result = image.astype(int) + int(value)      # 넓은 자료형에서 더하고
    return np.clip(result, 0, 255).astype(np.uint8)     # 0~255로 자른다
 
with gr.Blocks(title="밝기 보정") as demo:
    gr.Markdown("# 작업장 사진 밝기 보정")
    photo = gr.Image(label="원본 사진")
    level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
    button = gr.Button("적용", variant="primary")
    output = gr.Image(label="결과 사진")
 
    button.click(brighten, inputs=[photo, level], outputs=output)     # 눌렀을 때
    level.release(brighten, inputs=[photo, level], outputs=output)    # 손잡이를 놓았을 때
 
sample = np.array([[[10, 120, 240]]], dtype=np.uint8)                 # 픽셀 하나로 시험
print(sample[0, 0], "→ +40:", brighten(sample, 40)[0, 0], "→ -40:", brighten(sample, -40)[0, 0])
demo.launch()