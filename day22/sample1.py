import os
import pandas as pd
import plotly.graph_objects as go
articles = [ # 관제와 닿는 조항 (요약)
    {"법령": "산업안전보건법", "조항": "제36조", "의무 주체": "사업주", "내용": "위험성평가 실시·기록"},
    {"법령": "산업안전보건법", "조항": "제38조", "의무 주체": "사업주", "내용": "추락·끼임 등 안전조치"},
    {"법령": "산업안전보건법", "조항": "제51조", "의무 주체": "사업주", "내용": "급박한 위험 시 작업중지"},
    {"법령": "중대재해처벌법", "조항": "제4조", "의무 주체": "경영책임자", "내용": "안전보건관리체계 구축·이행"},
    {"법령": "중대재해처벌법", "조항": "시행령 제4조", "의무 주체": "경영책임자", "내용": "위험요인 확인·개선 반기 점검"},
    {"법령": "개인정보 보호법", "조항": "제25조", "의무 주체": "개인정보처리자", "내용": "영상기기 설치·운영 제한"},
]

df = pd.DataFrame(articles)
print(df.to_string(index=False))
print("법령별 조항 수:", df.groupby("법령").size().to_dict())
print("의무 주체별:", df.groupby("의무 주체").size().to_dict())
fig = go.Figure(go.Table(header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white", size=13)),
cells=dict(values=[df[c] for c in df.columns], align="left", height=30)))
fig.update_layout(title="관제와 닿는 조항 - 의무 주체가 법마다 다르다", width=950, height=380)
os.makedirs("out", exist_ok=True)
df.to_csv("out/articles.csv", index=False, encoding="utf-8-sig")
fig.write_html("out/law_table.html") # 브라우저로 여는 파일
# fig.show() # 주피터에서는 바로 보기
