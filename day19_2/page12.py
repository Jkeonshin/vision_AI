import pandas as pd
import gradio as gr
def check_period(start, end):
    a = pd.to_datetime(start, errors="coerce")   # 날짜가 아니면 NaT(빈 날짜)
    b = pd.to_datetime(end, errors="coerce")
    if pd.isna(a) or pd.isna(b):
        return "날짜를 2026-11-02처럼 적어 주세요"
    if a > b:
        return "시작일이 종료일보다 늦습니다"
    return f"{a:%Y-%m-%d} ~ {b:%Y-%m-%d} ({(b - a).days + 1}일)"
with gr.Blocks(title="기간 선택") as demo:
    with gr.Row():
        start = gr.DateTime("2026-11-02", include_time=False, type="string", label="시작일")
        end = gr.DateTime("2026-11-13", include_time=False, type="string", label="종료일")
    button = gr.Button("확인", variant="primary")
    message = gr.Textbox(label="안내")
    button.click(check_period, [start, end], message)
for a, b in [("2026-11-02", "2026-11-06"), ("2026-11-06", "2026-11-02"), ("2026-13-40", "2026-11-06"), (None, "2026-11-06")]:
    print(a, b, "→", check_period(a, b))
demo.launch()