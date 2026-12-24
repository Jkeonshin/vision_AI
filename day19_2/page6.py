import gradio as gr
import event_stats as es
 
events = es.load_events("data/events.csv")
view = events[["이벤트ID", "시각", "구역", "유형"]].copy()           # 보여 줄 열만
view = view.sort_values("시각", ascending=False)                     # 최근 것이 위로
view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")            # 초는 뺀다
 
with gr.Blocks(title="이벤트 현황") as demo:
    gr.Markdown("# 작업장 이벤트 현황")
    with gr.Tab("목록"):                         # 첫 번째 탭
        gr.Dataframe(view, interactive=False, max_height=400)
    with gr.Tab("구역별 건수"):                  # 두 번째 탭
        gr.Dataframe(es.count_by(events, "구역"), interactive=False)
 
print("목록", len(view), "줄, 맨 위:", view.iloc[0].tolist())
demo.launch()