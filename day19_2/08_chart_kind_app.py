# 슬라이드 30. 종합 실습 - ③ 집계 기준을 바꾸는 차트 (학생용)
#
# ■ 문제  구역·유형·시간대·날짜 중 무엇으로 셀지 고르면 알맞은 그래프와 표가 함께 바뀌는 화면을 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Radio, gr.Dropdown, gr.Plot, gr.Dataframe, gr.on
#   - px.bar, px.line, if문, 함수
#   - dt.normalize, pd.date_range, reindex, strftime
#
# ■ 할 일
#   ① count_table(part, 기준) : 기준에 맞는 '항목, 건수' 표 반환
#   ② 시간대는 24줄, 날짜는 기간의 모든 날짜를 0건까지 채우기
#   ③ 구역·유형은 막대그래프, 시간대·날짜는 선그래프로 그리기
#   ④ 기준이나 구역을 바꾸면 차트와 표가 함께 바뀌게 연결
#   ⑤ 네 기준 모두 표의 합계와 차트의 합계가 목록 건수와 같은지 출력
#   ⑥ 0건이면 차트와 표를 비우고 안내 문구 표시
#
# ■ 출력 예
#   구역: Bar, 표 5줄, 합계 117 = 117 = 117건
#   유형: Bar, 표 4줄, 합계 117 = 117 = 117건
#   시간대: Scatter, 표 24줄, 합계 117 = 117 = 117건
#   날짜: Scatter, 표 12줄, 합계 117 = 117 = 117건
#   B구역 날짜별: [3, 7, 1, 4, 2, 0, 0, 3, 2, 3, 3, 3]
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 열 이름을 '항목'으로 통일하면 그리는 코드가 하나로 끝난다
#   • 날짜 채우기 : reindex(pd.date_range(첫날, 마지막 날), fill_value=0)
#   • 가로축의 11-02가 다른 날짜로 바뀌면 update_xaxes(type='category')
#   • 선그래프 : 이어지는 값, 막대그래프 : 나뉘는 값
#   • rename(columns={'구역': '항목'})
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import plotly.express as px
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())
BASES = ["구역", "유형", "시간대", "날짜"]
DAYS = pd.date_range("2026-11-02", "2026-11-13")       # 자료의 모든 날짜

# 여기에 코드를 작성하세요
