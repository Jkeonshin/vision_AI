import os
import pandas as pd
import plotly.graph_objects as go

roles = ["안전관리자", "관제 엔지니어", "관제 요원", "관리감독자"]
rows = [["카메라 입력", "○", "●", "-", "-"], ["감지", "-", "●", "○", "-"],
["판정", "●", "○", "-", "○"], ["알림", "○", "○", "●", "○"],
["조치", "○", "-", "○", "●"], ["보고", "●", "○", "-", "○"]]
df = pd.DataFrame(rows, columns=["단계"] + roles) # 리스트의 리스트 → 표
for i in range(len(df)): # 단계마다
    count = 0   
for role in roles: # 역할마다
    if df.loc[i, role] == "●":
        count += 1
    print(df.loc[i, "단계"], "주관", count, "명", "정상" if count == 1 else "확인 필요")
color = {"●": "#5D77FB", "○": "#DCE3FE", "-": "white"} # 표시 → 칸 색
fill = [["#F4F4F4"] * len(df)] + [[color[m] for m in df[r]] for r in roles]
fig = go.Figure(go.Table(header=dict(values=list(df.columns), fill_color="#33395C", font=dict(color="white")),
cells=dict(values=[df[c] for c in df.columns], fill_color=fill, align="center")))
fig.update_layout(title="역할표 - 진한 칸이 그 단계의 주관", width=900, height=420)
os.makedirs("out", exist_ok=True)
fig.write_html("out/role_table.html")