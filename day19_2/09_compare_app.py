# 슬라이드 32. 종합 실습 - ④ 여러 구역 비교 (선택) (학생용)
#
# ■ 문제  구역을 여러 개 골라 시간대별 흐름을 한 그래프에서 비교하고, 건수와 비율 중 무엇으로 볼지 고르게 한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Dropdown(multiselect=True), gr.Radio, gr.on
#   - pd.concat, px.line(color, color_discrete_map)
#   - es.count_by_hour, for문, max, 리스트
#
# ■ 할 일
#   ① 고른 구역마다 시간대별 24줄 표를 만들고 구역 이름 붙이기
#   ② 표를 하나로 이어 붙여 구역마다 색이 다른 선그래프 그리기
#   ③ '비율'을 고르면 구역의 전체 건수로 나눠 %로 표시
#   ④ 구역마다 색을 고정해 선택을 바꿔도 같은 색 유지
#   ⑤ 구역마다 가장 많은 시간을 동점까지 글로 표시
#   ⑥ 아무 구역도 고르지 않으면 그래프를 비우고 안내
#
# ■ 출력 예
#   ['A구역', 'B구역'] 건수 → 선 2 개
#     A구역 52건: 가장 많은 시간 [13]시 (6건)
#     B구역 31건: 가장 많은 시간 [14]시 (6건)
#   ['A구역', '출입구'] 비율(%) → 선 2 개
#     A구역 52건: 가장 많은 시간 [13]시 (6건)
#     출입구 12건: 가장 많은 시간 [14]시 (3건)
#   [] 건수 → 선 0 개
#     비교할 구역을 하나 이상 골라 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • multiselect=True면 함수에 리스트가 들어온다
#   • 아무것도 고르지 않으면 빈 리스트
#   • pd.concat(표 리스트)
#   • 건수가 적은 구역의 비율은 한 건에도 크게 흔들린다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import plotly.express as px
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
COLORS = {"A구역": "#5B75F5", "B구역": "#F2992E", "C구역": "#2E9E7A", "출입구": "#C65BCF", "구역 미상": "#8A91A3"}

# 여기에 코드를 작성하세요
