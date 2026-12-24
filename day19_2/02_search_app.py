# 슬라이드 13. 실습 - 기간·구역·유형으로 검색하기 (학생용)
#
# ■ 문제  조건 네 개를 모두 적용해 목록을 보여 주고, 날짜가 잘못되면 이유를 알려 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.DateTime(type='string'), gr.Dropdown, gr.Button
#   - pd.to_datetime(errors='coerce'), pd.isna
#   - es.filter_events, if문, 함수
#
# ■ 할 일
#   ① 자료의 첫날과 마지막 날을 날짜 칸의 처음 값으로 쓰기
#   ② 날짜가 비었거나 잘못되면 표를 비우고 안내 문구 반환
#   ③ 시작일이 종료일보다 늦어도 안내 문구 반환
#   ④ '전체'는 조건 없음으로 바꿔 기간·구역·유형으로 거르기
#   ⑤ 조회 버튼에 연결하고, 조건 다섯 가지로 시험
#
# ■ 출력 예
#   2026-11-02 / 2026-11-13 / 전체 / 전체 → 117건
#   2026-11-02 / 2026-11-06 / A구역 / 전체 → 33건
#   2026-11-07 / 2026-11-08 / 전체 / 전체 → 0건
#   2026-11-13 / 2026-11-02 / 전체 / 전체 → 시작일이 종료일보다 늦습니다
#   11월 2일 / 2026-11-06 / 전체 / 전체 → 날짜를 2026-11-02처럼 적어 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())
kinds = ["전체"] + sorted(events["유형"].unique())
tests = [("2026-11-02", "2026-11-13", "전체", "전체"), ("2026-11-02", "2026-11-06", "A구역", "전체"),
         ("2026-11-07", "2026-11-08", "전체", "전체"), ("2026-11-13", "2026-11-02", "전체", "전체"),
         ("11월 2일", "2026-11-06", "전체", "전체")]

# 여기에 코드를 작성하세요

first_day = events["시각"].min().strftime("%Y-%m-%d")
last_day = events["시각"].max().strftime("%Y-%m-%d")

def search_events(start, end, zone, kind):
    start_date = pd.to_datetime(start, errors="coerce")
    end_date = pd.to_datetime(end, errors="coerce")
    if pd.isna(start_date) or pd.isna(end_date):
        return events.iloc[:0], "날짜를 2026-11-02처럼 적어 주세요"
    if start_date > end_date:
        return events.iloc[:0], "시작일이 종료일보다 늦습니다"
    selected_zone = None if zone == "전체" else zone
    selected_kind = None if kind == "전체" else kind
    result = es.filter_events(events, start_date, end_date, selected_zone, selected_kind)
    return result, f"{len(result)}건"

for test_start, test_end, test_zone, test_kind in tests:
    test_result, test_message = search_events(test_start, test_end, test_zone, test_kind)
    print(f"{test_start} / {test_end} / {test_zone} / {test_kind} → {test_message}")

with gr.Blocks() as demo:
    start = gr.DateTime(first_day, include_time=False, type="string", label="시작일")
    end = gr.DateTime(last_day, include_time=False, type="string", label="종료일")
    zone = gr.Dropdown(choices=zones, value="전체", label="구역")
    kind = gr.Dropdown(choices=kinds, value="전체", label="유형")
    search_button = gr.Button("조회")
    result_table = gr.Dataframe(interactive=False, label="조회 결과")
    result_message = gr.Textbox(label="안내")
    search_button.click(
        search_events,
        inputs=[start, end, zone, kind],
        outputs=[result_table, result_message],
    )

if __name__ == "__main__":
    demo.launch()
