import cv2
import gradio as gr
def describe(image):                             # image : 올린 사진
    h, w = image.shape[:2]
    r, g, b = image[145, 70]                     # 조끼 위의 점 하나
    return f"{image.dtype} {w}x{h}, 조끼 픽셀 빨강 {r} 초록 {g} 파랑 {b}"
bgr = cv2.imread("data/cctv_day.png")            # OpenCV는 파랑-초록-빨강 순서
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)       # 화면과 같은 빨강-초록-파랑 순서
print("바꾸지 않음:", describe(bgr))
print("RGB로 바꿈:", describe(rgb))
demo = gr.Interface(fn=describe,
inputs=gr.Image(label="사진"), 
outputs=gr.Textbox(label="설명"))
demo.launch()