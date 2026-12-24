import gradio as gr


def add_number (a, b):
    return a+b

interface=gr.Interface(fn=add_number,
            inputs=[
              gr.Number (label='첫번째 숫자'),
              gr.Number (label='두번쩨 숫자'),
              ],
            outputs=[ gr. Number (label="sum")])

interface. launch()