import os
from pathlib import Path

import pandas as pd
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "day17" / "data" / "events.csv"
df = pd.read_csv(DATA_PATH, encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])
table = df.groupby("구역").size().reset_index(name="건수")
table = table.sort_values("건수", ascending=False) # 많은 순서로
fig = px.bar(table, x="구역", y="건수", text="건수", # 표, 가로축, 세로축, 글자
title="구역별 이벤트 건수 (2026-11-02 ~ 11-13)")
fig.update_traces(textposition="outside", cliponaxis=False) # 숫자를 막대 위에
OUT_DIR = BASE_DIR / "out"
os.makedirs(OUT_DIR, exist_ok=True)
fig.write_html(OUT_DIR / "zone_bar.html") # 브라우저로 여는 파일
# fig.show() # 주피터에서는 바로 보기
print("막대 순서:", list(fig.data[0].x))
print("막대 높이:", [int(v) for v in fig.data[0].y])
print("높이 합계:", int(sum(fig.data[0].y)))

fig.show()
