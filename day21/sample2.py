import os
import plotly.express as px


stays = [ # 위험구역 안에서 감지된 기록 (초)
{"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
{"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
{"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
{"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
{"사람": "작업자4", "진입": 35, "이탈": 37, "안전모": False},
{"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
]
STAY_LIMIT = 5 # 판정 조건 : 5초 이상 머물면

alerts = []
for s in stays:
    stay = s["이탈"] - s["진입"] # 머문 시간(초) if stay >= STAY_LIMIT and not s["안전모"]:
    if stay >= STAY_LIMIT and not s["안전모"]: # 오래 머물고 + 미착용
        alerts.append(s["사람"])

no_helmet = len([s for s in stays if not s["안전모"]]) # 미착용으로 감지된 수
fig = px.bar(x=["사람 감지", "미착용 감지", "경보"], y=[len(stays), no_helmet, len(alerts)],
text_auto=True, title=f"감지 6건 중 경보는 {len(alerts)}건 - 구역 안 {STAY_LIMIT}초 이상 미착용만")
fig.update_layout(xaxis_title="", yaxis_title="건수 (건)")
os.makedirs("out", exist_ok=True)
fig.write_html("out/alert_rule.html")
print("경보:", alerts)
print("막대 높이:", [int(v) for v in fig.data[0].y])