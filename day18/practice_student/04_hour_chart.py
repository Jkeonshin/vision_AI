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

hour = df.groupby(df["시각"].dt.hour).size()  # 실제 기록이 있는 시간대별 건수를 센다.
raw_table = hour.rename_axis("시간").reset_index(name="건수")  # 0건인 시간을 제외한 표를 만든다.
full = hour.reindex(range(24), fill_value=0)  # 0시부터 23시까지 빠진 시간에 0을 채운다.
full_table = full.rename_axis("시간").reset_index(name="건수")  # 보정한 시간대별 표를 만든다.
fig_raw = px.line(raw_table, x="시간", y="건수", markers=True, title="0건 시간 제외 시간대별 이벤트 건수")  # 빠진 시간을 제외한 선그래프를 만든다.
fig_full = px.line(full_table, x="시간", y="건수", markers=True, title="0~23시 시간대별 이벤트 건수")  # 0건 시간을 포함한 선그래프를 만든다.
raw_at_12 = raw_table.loc[raw_table["시간"] == 12, "건수"].tolist()  # 0건 제외 표에서 12시 값을 찾는다.
full_at_12 = full_table.loc[full_table["시간"] == 12, "건수"].tolist()  # 0건 포함 표에서 12시 값을 찾는다.
peak_hour = int(full[full == full.max()].index[0])  # 가장 많은 건수가 기록된 첫 시간대를 찾는다.
fig_full.update_xaxes(dtick=2)  # 가로축 눈금을 2시간 간격으로 설정한다.
fig_full.update_yaxes(rangemode="tozero")  # 세로축이 0부터 시작하도록 설정한다.
fig_full.add_vline(x=peak_hour)  # 가장 많은 시간에 세로선을 추가한다.
output_path = os.path.join(FOLDER, "hour_line.html")  # 결과 HTML 파일의 저장 경로를 만든다.
fig_full.write_html(output_path)  # 보정한 선그래프를 HTML 파일로 저장한다.
print(f"점 개수: {len(fig_raw.data[0].x)} / {len(fig_full.data[0].x)}")  # 두 그래프의 점 개수를 출력한다.
print(f"12시: {raw_at_12} / {full_at_12}")  # 두 그래프의 12시 값을 비교해 출력한다.
print(f"가장 많은 시간: {peak_hour} 시 / 저장: {os.path.exists(output_path)}")  # 최다 시간과 저장 성공 여부를 출력한다.
print("정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.")  # 0건 시간을 채워야 하는 이유를 해석한다.

