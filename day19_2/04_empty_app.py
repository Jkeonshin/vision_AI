# 슬라이드 21. 실습 - 결과가 없을 때 다음 할 일 알려 주기 (학생용)
#
# ■ 문제  조회 결과가 0건이면 이전 표와 차트를 비우고, 어느 조건을 풀면 몇 건이 나오는지 알려 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - es.filter_events, len, if문, 리스트 append
#   - 0줄인 표, None으로 차트 비우기
#   - gr.Textbox(lines), gr.Plot, gr.Dataframe, gr.Button
#
# ■ 할 일
#   ① 조건에 맞는 기록이 있으면 건수, 목록, 시간대별 차트 반환
#   ② 0건이면 목록은 0줄인 표, 차트는 None을 돌려줘 이전 결과 비우기
#   ③ 구역 조건만 풀었을 때와 유형 조건만 풀었을 때의 건수 세기
#   ④ 1건 이상 나오는 방법만 안내 문구에 넣기
#   ⑤ 결과가 있는 조건과 없는 조건을 번갈아 시험
#
# ■ 출력 예
#   9건 / 표 9 줄 / 차트 비움: False
#   'C구역 / 출입 미승인' 조건에 맞는 기록이 없습니다.
#   구역을 '전체'로 바꾸면 9건이 있습니다.
#   유형을 '전체'로 바꾸면 18건이 있습니다. / 표 0 줄 / 차트 비움: True
#   '출입구 / 유형 미상' 조건에 맞는 기록이 없습니다.
#   구역을 '전체'로 바꾸면 2건이 있습니다.
#   유형을 '전체'로 바꾸면 12건이 있습니다. / 표 0 줄 / 차트 비움: True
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
tests = [("출입구", "출입 미승인"), ("C구역", "출입 미승인"), ("출입구", "유형 미상")]

# 여기에 코드를 작성하세요
