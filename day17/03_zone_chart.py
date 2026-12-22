# 슬라이드 20. 실습 - 구역별 막대그래프 (학생용)
#
# ■ 문제  구역별 건수를 막대그래프로 그려 저장하고, 그래프에 들어간 값이 표와 같은지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - groupby, size, reset_index, sort_values
#   - px.bar(text, title), update_layout, update_traces
#   - fig.write_html, fig.data
#
# ■ 할 일
#   ① 구역별 건수 표를 많은 순서로 만들기
#   ② 막대 위에 건수를 표시하고 축 제목에 단위 쓰기
#   ③ 가장 많은 구역과 비율이 들어간 제목을 코드로 만들기
#   ④ 1위 막대만 주황, 나머지는 회색으로 칠하기
#   ⑤ zone_bar.html로 저장하고 막대 높이의 합이 전체 건수와 같은지 출력
#
# ■ 출력 예
#   제목: A구역이 전체의 44%로 가장 많다
#   막대: {'A구역': 52, 'B구역': 31, 'C구역': 18, '출입구': 12, '구역 미상': 4}
#   합계 확인: True 117
#   저장: True
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import pandas as pd
import plotly.express as px

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요
