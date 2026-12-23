import os
import pandas as pd
import plotly.express as px
 
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
hour = df.groupby(df["시각"].dt.hour).size()
full = hour.reindex(range(24), fill_value=0)               # 0건인 시간도 넣기

table = pd.DataFrame({"시": full.index, "건수": full.values})
fig=px.line(table, x='시', y='건수' , markers=True, title="시간대별 이벤트 건수")
fig.show()

# print(full.index)
# print(full.values)