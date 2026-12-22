# 슬라이드 21. 실습 - 시간대별 선그래프 (학생용)
#
# ■ 문제  0건을 빼고 그린 선과 넣고 그린 선을 비교해, 빠진 시간이 그래프를 어떻게 왜곡하는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - dt.hour, groupby, reindex(fill_value=0)
#   - px.line(markers), update_xaxes, update_yaxes
#   - add_vline, fig.write_html, fig.data
#
# ■ 할 일
#   ① 시간대별 건수를 그대로 쓴 선그래프 만들기
#   ② 0~23시를 모두 채운 선그래프 만들기
#   ③ 두 그래프의 점 개수와 12시 값 비교해 출력
#   ④ ②에 2시간 눈금, 0부터 시작하는 세로축, 가장 많은 시간의 세로선 추가
#   ⑤ hour_line.html로 저장하고 점심시간에 대한 해석을 한 줄로 출력
#
# ■ 출력 예
#   점 개수: 17 / 24
#   12시: [] / [0]
#   가장 많은 시간: 14 시 / 저장: True
#   정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.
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
