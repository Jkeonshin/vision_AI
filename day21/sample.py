# 표 만들기 

import os
import pandas as pd
import plotly.graph_objects as go
stages = [
    {"단계": "카메라 입력", "하는 일": "현장 영상을 서버로 보낸다",
    "담당자": "관제 엔지니어", "확인 항목": "야간 화면에 사람 상자가 나오는가"},
    {"단계": "감지", "하는 일": "사람·안전모·조끼를 찾는다",
    "담당자": "관제 엔지니어", "확인 항목": "주 1회 놓친 장면 수"},
    {"단계": "판정", "하는 일": "구역·시간 조건으로 경보를 정한다",
    "담당자": "안전관리자", "확인 항목": "조건이 작업 표준과 같은가"},
    {"단계": "알림", "하는 일": "경광등·관제 화면·휴대폰으로 알린다",
    "담당자": "관제 요원", "확인 항목": "10초 안에 도착했는가"},
    {"단계": "보고", "하는 일": "조치 기록과 월간 통계를 만든다",
    "담당자": "안전관리자", "확인 항목": "월간 조치 완료율"},
]

df = pd.DataFrame(stages) # 딕셔너리 1개 = 표의 한 줄
print(df.to_string(index=False))
print("담당자별 단계 수:", df.groupby("담당자").size().to_dict())
fig = go.Figure(go.Table(
    header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white")), # 머리글
    cells=dict(values=[df[c] for c in df.columns], align="left", height=30))) # 본문(열 단위)
fig.update_layout(title="관제 시스템 단계표 - 단계마다 담당자 1명", width=950, height=420)
os.makedirs("out", exist_ok=True)
df.to_csv("out/stages.csv", index=False, encoding="utf-8-sig") # 엑셀에서 한글이 안 깨지게
fig.write_html("out/stages.html") # 브라우저로 여는 파일





