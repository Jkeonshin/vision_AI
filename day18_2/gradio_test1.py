import gradio as gr
# def add_number(a, b):
#     return a+b
# interface=gr.Interface(fn=add_number,
#             inputs=[  
#                  gr.Number(label='첫번째 숫자')
#                 , gr.Number(label='두번쩨 숫자')   
#                   ]   , 
#             outputs=[  gr.Number(label='sum')]   )
# interface.launch()



def square_number(number):
      return number**2

interface = gr.Interface(fn=square_number,
                     inputs=gr.Slider(minimum=0, maximum=100, step=1, label="숫자선택")
                     , outputs=gr.Number(label="제곱결과"))
interface.launch()

