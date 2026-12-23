import pandas as pd
import os
import plotly.express as px
import os

fig = px.bar(table, x="구역", y="건수", text="건수", title=title)
colors = ["#F2992E" if z == top["구역"] else "#B8BDC9" for z in table["구역"]]
fig.update_traces(marker_color=colors, textposition="outside", cliponaxis=False)   # 색, 숫자 위치
fig.update_layout(yaxis_title="건수 (건)", xaxis_title="", font_size=16)
path = os.path.join(FOLDER, "zone_bar.html")
fig.write_html(path)

heights = [int(v) for v in fig.data[0].y]              # 그래프에 들어간 값
print("제목:", fig.layout.title.text)
print("막대:", dict(zip(fig.data[0].x, heights)))
print("합계 확인:", sum(heights) == len(df), sum(heights))
print("저장:", os.path.exists(path))


# table = df.groupby("구역").size().reset_index(name="건수")  # 구역별 이벤트 건수를 표로 만든다.
# table = table.sort_values("건수", ascending=False)  # 건수가 많은 구역부터 정렬한다.
# total_count = int(table["건수"].sum())  # 전체 이벤트 건수를 계산한다.
# top_zone = table.iloc[0]["구역"]  # 가장 많은 구역의 이름을 가져온다.
# top_count = int(table.iloc[0]["건수"])  # 가장 많은 구역의 건수를 가져온다.
# top_ratio = round(top_count / total_count * 100)  # 가장 많은 구역의 전체 비율을 반올림한다.
# title = f"{top_zone}이 전체의 {top_ratio}%로 가장 많다"  # 구역명과 비율을 넣어 제목을 만든다.
# fig = px.bar(table, x="구역", y="건수", text="건수", title=title)  # 구역별 건수 막대그래프를 만든다.
# fig.update_layout(xaxis_title="구역", yaxis_title="건수")  # 가로축과 세로축 제목에 단위를 표시한다.
# colors = ["orange"] + ["gray"] * (len(table) - 1)  # 1위는 주황색, 나머지는 회색으로 정한다.
# fig.update_traces(marker_color=colors, textposition="outside", cliponaxis=False)  # 막대 색상과 막대 위 숫자 위치를 설정한다.
# output_path = os.path.join(FOLDER, "zone_bar.html")  # 결과 HTML 파일의 저장 경로를 만든다.
# fig.write_html(output_path)  # 그래프를 HTML 파일로 저장한다.
# bar_values = [int(value) for value in fig.data[0].y]  # 그래프에 들어간 막대 높이를 정수 목록으로 만든다.
# bar_map = dict(zip(fig.data[0].x, bar_values))  # 구역과 막대 높이를 하나의 딕셔너리로 묶는다.
# print(f"제목: {title}")  # 코드로 만든 그래프 제목을 출력한다.
# print(f"막대: {bar_map}")  # 구역별 막대 높이를 출력한다.
# print(f"합계 확인: {sum(bar_values) == len(df)} {len(df)}")  # 막대 높이의 합과 전체 행 수가 같은지 확인한다.
# print(f"저장: {os.path.exists(output_path)}")  # HTML 파일이 실제로 저장됐는지 확인한다.
