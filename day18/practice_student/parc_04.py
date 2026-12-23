import pandas as pd
import os
import plotly.express as px

df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
                 
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)
hour = df.groupby(df["시각"].dt.hour).size()
raw = pd.DataFrame({"시": hour.index, "건수": hour.values})        # 있는 시간만
full = hour.reindex(range(24), fill_value=0)
table = pd.DataFrame({"시": full.index, "건수": full.values})      # 24시간 모두

fig1 = px.line(raw, x="시", y="건수", markers=True)
fig2 = px.line(table, x="시", y="건수", markers=True, title="이벤트는 14시에 가장 많고 12시에는 없다")



print("점 개수:", len(fig1.data[0].x), "/", len(fig2.data[0].x))
print("12시:", raw.loc[raw["시"] == 12, "건수"].tolist(), "/", table.loc[table["시"] == 12, "건수"].tolist())

fig2.show()


# peak = int(full.idxmax())                              # 가장 많은 시간
# fig2.update_xaxes(dtick=2)                             # 2시간마다 눈금
# fig2.update_yaxes(rangemode="tozero")                  # 0부터 시작
# fig2.add_vline(x=peak, line_dash="dash", line_color="#F2992E")     # 세로 점선
# path = os.path.join(FOLDER, "hour_line.html")
# fig2.write_html(path)
# print("가장 많은 시간:", peak, "시 / 저장:", os.path.exists(path))
# print("정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.")