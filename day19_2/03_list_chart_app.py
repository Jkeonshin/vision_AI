# 슬라이드 17. 실습 - 목록과 차트 함께 갱신하기 (학생용)
#
# ■ 문제  구역과 유형을 바꾸면 목록, 구역별 막대그래프, 시간대별 선그래프가 같은 자료로 함께 바뀌게 한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Plot, gr.Tab, gr.Dropdown, change
#   - px.bar, px.line, update_xaxes, update_yaxes, update_traces
#   - es.filter_events, es.count_by, es.count_by_hour
#
# ■ 할 일
#   ① 조건으로 한 번만 골라 part에 담기
#   ② part로 목록, 구역별 막대그래프, 시간대별 선그래프 만들기
#   ③ 탭 세 개(목록, 구역별, 시간대별)에 놓기
#   ④ 선택 목록 두 개 중 무엇을 바꿔도 네 곳(건수, 목록, 차트 2개)이 함께 갱신되게 연결
#   ⑤ 조건 세 가지에서 목록 건수와 두 차트의 합계가 같은지 출력
#
# ■ 출력 예
#   전체 / 전체 → 117건 [목록, 막대, 선] [117, 117, 117] 일치
#   B구역 / 전체 → 31건 [목록, 막대, 선] [31, 31, 31] 일치
#   B구역 / 안전모 미착용 → 19건 [목록, 막대, 선] [19, 19, 19] 일치
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import plotly.express as px
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())
kinds = ["전체"] + sorted(events["유형"].unique())
tests = [("전체", "전체"), ("B구역", "전체"), ("B구역", "안전모 미착용")]

# 여기에 코드를 작성하세요
