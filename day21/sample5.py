
#구성도 그리기

import os
import plotly.graph_objects as go
boxes = [("현장 카메라", "관제 엔지니어", False), ("분석 서버", "관제 엔지니어", False),
("관제 화면", "관제 요원", False), ("현장 조치", "관리감독자", True), ("보고", "안전관리자", True)]
fig = go.Figure()
for i, (name, owner, person) in enumerate(boxes):
    x0 = i * 2.4 # 상자 너비 1.8 + 간격 0.6 
    fig.add_shape(type="rect", x0=x0, y0=0, x1=x0 + 1.8, y1=1, # 왼쪽 아래 ~ 오른쪽 위
    fillcolor="#FFF4E5" if person else "#EEF1FF") # 사람 단계는 주황
    fig.add_annotation(x=x0 + 0.9, y=0.5, text=f"<b>{name}</b>", showarrow=False)
    fig.add_annotation(x=x0 + 0.9, y=-0.25, text=f"담당: {owner}", showarrow=False)
    if i < len(boxes) - 1: # 마지막 상자 뒤에는 화살표 없음
        fig.add_annotation(x=x0 + 2.4, y=0.5, ax=x0 + 1.8, ay=0.5, # 끝(x, y) ← 시작(ax, ay)
            xref="x", yref="y", axref="x", ayref="y", text="", showarrow=True, arrowhead=3)
        fig.update_xaxes(visible=False, range=[-0.3, len(boxes) * 2.4]) # 축 숨기기, 보여 줄 범위
        fig.update_yaxes(visible=False, range=[-0.6, 1.4])
        fig.update_layout(title="관제 시스템 구성도 (파랑: 장치, 주황: 사람)", plot_bgcolor="white", width=1150, height=320)
os.makedirs("out", exist_ok=True)
fig.write_html("out/flow.html")
print("상자", len(fig.layout.shapes), "개 / 사람 단계:", [b[0] for b in boxes if b[2]])



