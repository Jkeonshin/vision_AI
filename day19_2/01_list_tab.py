# 슬라이드 9. 실습 - 목록과 건수를 탭으로 나누기 (학생용)
#
# ■ 문제  이벤트 기록을 읽기 쉬운 표로 다듬고, 목록·구역별·유형별 세 탭이 있는 화면을 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Blocks, gr.Tab, gr.Dataframe(interactive=False)
#   - sort_values, strftime, fillna, copy
#   - es.load_events, es.count_by
#
# ■ 할 일
#   ① 이벤트ID, 시각, 구역, 유형, 작업자번호만 골라 최근 순서로 정렬
#   ② 시각은 분까지만, 빈 작업자번호는 '확인 안 됨'으로 표시
#   ③ 구역별 건수와 유형별 건수 표에 비율(%) 열 추가
#   ④ 탭 세 개에 표를 하나씩 놓기
#   ⑤ 원본 표는 바뀌지 않았는지, 두 건수 표의 합계가 117인지 출력
#
# ■ 출력 예
#   맨 위: ['E0120', '2026-11-13 21:28', 'B구역', '위험구역 침범', '확인 안 됨']
#   확인 안 됨: 46 건 / 원본 빈칸: 46 건
#      구역  건수  비율(%)
#     A구역  52   44.4
#     B구역  31   26.5
#     C구역  18   15.4
#     출입구  12   10.3
#   구역 미상   4    3.4
#   합계: 117 117
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")

# 여기에 코드를 작성하세요

original_events = events.copy()
list_table = events[["이벤트ID", "시각", "구역", "유형", "작업자번호"]].copy()
list_table["시각"] = list_table["시각"].dt.strftime("%Y-%m-%d %H:%M")
list_table["작업자번호"] = list_table["작업자번호"].fillna("확인 안 됨")
list_table = list_table.sort_values("시각", ascending=False)

count_events = events.copy()
count_events["구역"] = count_events["구역"].fillna("구역 미상")
count_events["유형"] = count_events["유형"].fillna("유형 미상")

zone_table = es.count_by(count_events, "구역").copy()
zone_table["비율(%)"] = (zone_table["건수"] / zone_table["건수"].sum() * 100).round(1)
kind_table = es.count_by(count_events, "유형").copy()
kind_table["비율(%)"] = (kind_table["건수"] / kind_table["건수"].sum() * 100).round(1)

print(f"맨 위: {list_table.iloc[0].tolist()}")
print(f"확인 안 됨: {list_table['작업자번호'].eq('확인 안 됨').sum()} 건 / 원본 빈칸: {events['작업자번호'].isna().sum()} 건")
print(zone_table.to_string(index=False))
print(f"합계: {zone_table['건수'].sum()} {kind_table['건수'].sum()}")

with gr.Blocks() as demo:
    with gr.Tab("목록"):
        gr.Dataframe(value=list_table, interactive=False)
    with gr.Tab("구역별"):
        gr.Dataframe(value=zone_table, interactive=False)
    with gr.Tab("유형별"):
        gr.Dataframe(value=kind_table, interactive=False)

print(f"원본 그대로: {events.equals(original_events)}")

if __name__ == "__main__":
    demo.launch()
