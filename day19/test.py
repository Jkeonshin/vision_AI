import gradio as gr
import cv2
def favorite_color(select_option):
    if  not select_option:
       return "색상을 선택해주세요"
    else:
        return f'좋아하는 색상은 {", ".join(select_option)}입니다.'
    

interface=gr.Interface(
    fn=favorite_color,
    inputs=[
        gr.CheckboxGroup(choices=['red','green','blue','yellow'], label='색상선택'),
    ],
    outputs=gr.Textbox(label='결과') # 이미지 자체를 객체 전달
)

interface.launch()