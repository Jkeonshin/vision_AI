import os
import pandas as pd
import plotly.express as px
 
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
table = df.groupby(["구역", "유형"]).size().reset_index(name="건수")

colors = {"안전모 미착용": '#5B75F5', "위험구역 침범": "#F2992E",
          "출입 미승인": "#2E9E7A", "유형 미상": "#B8BDC9"}  # 유형마다 색 고정

print(table[['구역','건수','유형']])

fig=px.bar(table, x="구역", y="건수" , color="유형", 
            color_discrete_map=colors , 
            category_orders={"구역": ["A구역", "B구역", "C구역", "출입구", "구역 미상"]},
            title="A구역은 위험구역 침범이 가장 많다")

fig.show()

# https://hexa-coding.tistory.com/34


