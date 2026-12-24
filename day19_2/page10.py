import gradio as gr
import event_stats as es
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())                   # 자료에서 목록 만들기
kinds = ["전체"] + sorted(events["유형"].unique())

def search(zone, kind):
    zone = None if zone == "전체" else zone      # '전체'면 조건을 쓰지 않는다
    kind = None if kind == "전체" else kind
    part = es.filter_events(events, zone=zone, kind=kind)
    return f"{len(part)}건", part[["이벤트ID", "시각", "구역", "유형"]]
with gr.Blocks(title="이벤트 검색") as demo:
    with gr.Row():
        zone = gr.Dropdown(zones, value="전체", label="구역")
        kind = gr.Dropdown(kinds, value="전체", label="유형")
    count = gr.Textbox(label="조회 결과")
    table = gr.Dataframe(interactive=False)
    zone.change(search, [zone, kind], [count, table])                # 어느 쪽을 바꿔도
    kind.change(search, [zone, kind], [count, table])                # 조건 두 개를 모두 보낸다
print(zones)
print(search("전체", "전체")[0], search("A구역", "전체")[0], search("A구역", "안전모 미착용")[0])
demo.launch()