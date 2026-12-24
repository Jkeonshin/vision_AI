import cv2
import numpy as np
import gradio as gr
# 주어진 데이터 (작업장 사진과 시험할 밝기 값)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
tests = [("data/cctv_night.png", 60), ("data/cctv_day.png", 60), ("data/cctv_day.png", 100)]
def brighten(image, value):
    if image is None:                                  # 사진을 올리지 않았을 때
        return None, "사진을 먼저 올려 주세요"
    result = np.clip(image.astype(int) + int(value), 0, 255).astype(np.uint8)
    white = (result == 255).all(axis=2).mean() * 100   # 세 색이 모두 255인 픽셀
    return result, f"평균 밝기 {image.mean():.0f} → {result.mean():.0f}, 하얗게 된 픽셀 {white:.1f}%"
with gr.Blocks(title="밝기 보정") as demo:
    gr.Markdown("# 작업장 사진 밝기 보정")
    with gr.Row():                                     # 원본과 결과를 나란히
        photo = gr.Image(label="원본 사진")
        output = gr.Image(label="결과 사진")
    level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
    button = gr.Button("적용", variant="primary")
    message = gr.Textbox(label="설명")
    button.click(brighten, [photo, level], [output, message])
    level.release(brighten, [photo, level], [output, message])
for path, value in tests:                              # 화면 없이 함수부터 시험
    print(path, f"{value:+d}:", brighten(read_rgb(path), value)[1])
print("사진 없음:", brighten(None, 60))
demo.launch()