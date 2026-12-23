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

table = df.groupby("구역").size().reset_index(name="건수")  # 구역별 이벤트 건수를 표로 만든다.
table = table.sort_values("건수", ascending=False)  # 건수가 많은 구역부터 정렬한다.
total_count = int(table["건수"].sum())  # 전체 이벤트 건수를 계산한다.
top_zone = table.iloc[0]["구역"]  # 가장 많은 구역의 이름을 가져온다.
top_count = int(table.iloc[0]["건수"])  # 가장 많은 구역의 건수를 가져온다.
top_ratio = round(top_count / total_count * 100)  # 가장 많은 구역의 전체 비율을 반올림한다.
title = f"{top_zone}이 전체의 {top_ratio}%로 가장 많다"  # 구역명과 비율을 넣어 제목을 만든다.
fig = px.bar(table, x="구역", y="건수", text="건수", title=title)  # 구역별 건수 막대그래프를 만든다.
fig.update_layout(xaxis_title="구역", yaxis_title="건수")  # 가로축과 세로축 제목에 단위를 표시한다.
colors = ["orange"] + ["gray"] * (len(table) - 1)  # 1위는 주황색, 나머지는 회색으로 정한다.
fig.update_traces(marker_color=colors, textposition="outside", cliponaxis=False)  # 막대 색상과 막대 위 숫자 위치를 설정한다.
output_path = os.path.join(FOLDER, "zone_bar.html")  # 결과 HTML 파일의 저장 경로를 만든다.
fig.write_html(output_path)  # 그래프를 HTML 파일로 저장한다.
bar_values = [int(value) for value in fig.data[0].y]  # 그래프에 들어간 막대 높이를 정수 목록으로 만든다.
bar_map = dict(zip(fig.data[0].x, bar_values))  # 구역과 막대 높이를 하나의 딕셔너리로 묶는다.
print(f"제목: {title}")  # 코드로 만든 그래프 제목을 출력한다.
print(f"막대: {bar_map}")  # 구역별 막대 높이를 출력한다.
print(f"합계 확인: {sum(bar_values) == len(df)} {len(df)}")  # 막대 높이의 합과 전체 행 수가 같은지 확인한다.
print(f"저장: {os.path.exists(output_path)}")  # HTML 파일이 실제로 저장됐는지 확인한다.
