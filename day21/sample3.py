# CASE􃏇TABLE.PY
import os
import pandas as pd
import plotly.graph_objects as go
df = pd.read_csv("data/cases.csv", encoding="utf-8-sig") # 조사한 도입 사례
print("사례 수:", len(df), "/ 업종별:", df.groupby("업종").size().to_dict())
total, false_alarm, days = 4967, 462, 30 # 건설 현장 6곳 관제 결과
print(f"하루 평균 {total / days:.0f}건, 오경보 비율 {false_alarm / total * 100:.1f}%")
cols = ["사례", "감지 대상", "경보 받는 사람", "효과", "한계"] # 비교할 열만
fig = go.Figure(go.Table(
    columnwidth=[150, 120, 130, 220, 220], # 열 너비 비율
    header=dict(values=cols, fill_color="#5D77FB", font=dict(color="white")),
    cells=dict(values=[df[c] for c in cols], align="left", height=36)))
fig.update_layout(title="도입 사례 비교 - 효과와 한계를 같은 줄에서", width=1100, height=380)
os.makedirs("out", exist_ok=True)
fig.write_html("out/cases.html")