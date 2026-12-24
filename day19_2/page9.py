import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일
# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
def make_view(df):                                     # 보여 줄 모양으로 다듬기
    view = df[["이벤트ID", "시각", "구역", "유형", "작업자번호"]].copy()
    view = view.sort_values("시각", ascending=False)   # 최근 것이 위로
    view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")
    view["작업자번호"] = view["작업자번호"].fillna("확인 안 됨")
    return view
def with_rate(df, column):                             # 건수와 비율
    table = es.count_by(df, column)
    table["비율(%)"] = (table["건수"] / len(df) * 100).round(1)
    return table
view, by_zone, by_kind = make_view(events), with_rate(events, "구역"), with_rate(events, "유형")
with gr.Blocks(title="이벤트 현황") as demo:
    gr.Markdown(f"# 작업장 이벤트 현황 ({len(events)}건)")
    with gr.Tab("목록"):
        gr.Dataframe(view, interactive=False, max_height=420)
    with gr.Tab("구역별"):
        gr.Dataframe(by_zone, interactive=False)
    with gr.Tab("유형별"):
        gr.Dataframe(by_kind, interactive=False)
print("맨 위:", view.iloc[0].tolist())
print("확인 안 됨:", (view["작업자번호"] == "확인 안 됨").sum(), "건 / 원본 빈칸:", events["작업자번호"].isna().sum(), "건")
print(by_zone.to_string(index=False))
print("합계:", by_zone["건수"].sum(), by_kind["건수"].sum())
demo.launch()