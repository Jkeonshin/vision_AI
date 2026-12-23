import os
import pandas as pd
import plotly.express as px
 
df = pd.read_csv("data/events.csv"
, encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])
table= df.groupby("구역").size().reset_index(name='건수')
table = table. sort_values("건수", ascending=False)
fig = px.bar(table, x="구역", y="건수", text='건수',title="구역별 이벤트 건수 (2026-11-02 ~ 11-13)")
fig. update_traces(textposition="outside", cliponaxis=False) 
fig.write_html("zone_bar.html")
