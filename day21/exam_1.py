import os
import plotly.express as px
from daily_report import add_section # html 보고서처럼 만들어준다 안써도 무방하나 인용가능 

# 주어진 데이터
stays = [                                          # 위험구역 체류 기록 (초)
    {"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
    {"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
    {"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
    {"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
    {"사람": "작업자4", "진입": 35, "이탈": 39, "안전모": False},
    {"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
]
limits = [3, 5, 10]

# ① 기록마다 머문 시간(이탈 - 진입)을 계산해 출력
for s in stays:                                    # for문으로 stays 리스트의 딕셔너리 기록을 하나씩 꺼내 s에 담는다
    stay = s["이탈"] - s["진입"]                   # 딕셔너리 키("이탈", "진입")로 값을 꺼내 머문 시간(초)을 계산한다
    helmet = "착용" if s["안전모"] else "미착용"   # s["안전모"]가 True이면 "착용", False이면 "미착용" 문자열을 고른다
    print(f"{s['사람']}: 머문 시간 {stay}초 (안전모 {helmet})")  # f-string으로 변수 값을 문장에 끼워 넣어 출력한다

# ② 기준 3, 5, 10초마다 경보 수 출력 & ③ 놓친 수 함께 출력
chart_x = []                                       # 막대 그래프의 x축(기준 시간) 값을 모아 둘 빈 리스트를 만든다
chart_y = []                                       # 막대 그래프의 y축(건수) 값을 모아 둘 빈 리스트를 만든다
chart_kind = []                                    # 막대 색상 구분("경보" 또는 "놓침")을 모아 둘 빈 리스트를 만든다
candidates = []                                    # 놓친 수가 1건 이하인 기준(후보)을 모아 둘 빈 리스트를 만든다

for limit in limits:                               # limits([3, 5, 10])에서 기준 시간을 하나씩 꺼내 반복한다
    alerts = []                                    # 이번 기준에서 경보가 울릴 사람 이름을 담을 빈 리스트
    missed = []                                    # 이번 기준에서 미착용인데 경보를 놓친 사람 이름을 담을 빈 리스트
    for s in stays:                                # 전체 체류 기록을 하나씩 검사한다
        stay = s["이탈"] - s["진입"]               # 현재 기록의 머문 시간을 계산한다
        if stay >= limit and not s["안전모"]:      # 기준 이상 머물고(>=) 안전모가 미착용(not False == True)이면 경보
            alerts.append(s["사람"])               # append()로 경보 대상자의 이름을 alerts 리스트 끝에 추가한다
        elif stay < limit and not s["안전모"]:     # 기준 미만으로 머물렀지만(<) 안전모가 미착용이면 놓친 기록
            missed.append(s["사람"])               # append()로 놓친 사람 이름을 missed 리스트 끝에 추가한다

    alert_count = len(alerts)                      # len()으로 alerts 리스트에 담긴 경보 건수를 센다
    missed_count = len(missed)                     # len()으로 missed 리스트에 담긴 놓친 건수를 센다
    print(f"기준 {limit}초: 경보 {alert_count}건 {alerts}, 놓침 {missed_count}건")  # f-string으로 기준별 경보·놓침 수를 출력한다

    chart_x.append(f"{limit}초")                   # 그래프 x축에 현재 기준(예: "3초")을 추가한다 (경보 막대용)
    chart_y.append(alert_count)                    # 그래프 y축에 경보 건수를 추가한다
    chart_kind.append("경보")                      # 해당 막대의 구분 이름으로 "경보"를 추가한다

    chart_x.append(f"{limit}초")                   # 그래프 x축에 현재 기준(예: "3초")을 추가한다 (놓침 막대용)
    chart_y.append(missed_count)                   # 그래프 y축에 놓친 건수를 추가한다
    chart_kind.append("놓침")                      # 해당 막대의 구분 이름으로 "놓침"을 추가한다

    # ④ 놓친 수가 1 이하인 기준 모으기
    if missed_count <= 1:                          # 놓친 수가 1건 이하인지 if문으로 확인한다
        candidates.append(limit)                   # 조건을 만족한 기준 시간을 candidates 리스트에 추가한다

# ④ 놓친 수가 1 이하인 기준 중 가장 큰 값 선택
best_limit = max(candidates)                       # max()로 조건을 만족하는 기준 중 가장 큰 값을 고른다

# ⑤ 선택한 기준과 그 이유를 관리자 보고 한 줄로 출력
opinion = (                                        # f-string으로 관리자 보고 한 줄(내 판단 문장)을 만든다
    f"체류 시간 기준을 {best_limit}초로 정하면 짧은 오경보는 줄이면서도 "
    f"안전모 미착용 놓침을 1건 이하로 막을 수 있어 {best_limit}초를 선택한다."
)
print(f"선택한 기준: {best_limit}초")              # 최종 선택된 기준 시간을 출력한다
print(f"관리자 보고: {opinion}")                   # 관리자 보고 한 줄을 출력한다

# ⑥ 결과를 그려 out/p1_stay_limit.html로 저장하고, 문서 4절에 초안으로 넣기
fig = px.bar(                                      # plotly.express의 px.bar()로 막대 그래프를 만든다
    x=chart_x,                                     # x축 데이터: 기준 시간 ("3초", "5초", "10초")
    y=chart_y,                                     # y축 데이터: 각 구분의 건수
    color=chart_kind,                              # color: "경보"와 "놓침"을 서로 다른 색으로 구분한다
    barmode="group",                               # barmode="group": 경보·놓침 막대를 나란히 배치한다  막대그래프 파랑옆 빨강 있다 
    text_auto=True,                                # text_auto=True: 각 막대 위에 건수 숫자를 자동으로 표시한다
    title=f"체류 시간 기준별 경보·놓침 비교 (선택: {best_limit}초)",  # 그래프 제목을 f-string으로 설정한다
)
fig.update_layout(                                 # update_layout()으로 축 제목과 범례 제목을 다듬는다
    xaxis_title="기준 시간",                        # x축 제목 설정
    yaxis_title="건수 (건)",                        # y축 제목 설정
    legend_title="구분",                            # 범례 제목 설정
)

os.makedirs("out", exist_ok=True)                  # os.makedirs()로 out 폴더를 만든다 (이미 있어도 오류 없이 통과)
fig.write_html("out/p1_stay_limit.html")           # write_html()로 그래프를 브라우저에서 열 수 있는 HTML 파일로 저장한다

add_section(4, "초안", fig=fig, opinion=opinion)   # daily_report의 add_section()으로 문서 4절에 그래프와 내 판단을 초안으로 넣는다



# ------------------------------------------------------------------------------------------------------------

# 바이브 코딩용 작성 

# 조건 1 . 딕셔너리 리스트 , for문 , if/elif/ and not 리스트 append, len, max, f-string, px , bar, fig.write_html, add_section만 활용 
# 조건2 아래내용을 확인하여 출력 
# 2-1 기록마다 머문시간 (이탈-진입)을 계산해 출력 
# 2-2 기준 3, 5 , 10초마다 기준이상 머물고 안전모 미착용인 기록의 사람 이름을 모아 경보 수 출력 
# 2-3 미착용인데 경보가 안된 기록수(놓친수)를 함께 출력 
# 2-4 놓친수가 1이하인 기중중 가장 큰값을 선택 
# 2-5 선택한 기준과 그 이유를 관리자 보고로 한줄로 출력 
# 2-6 결과를 그려 out/p1_stay_limit.html로 저장하고 문서 4절에 초안으로넣기 (판단한문장)
# 조건3. 출력예를 참고하여 출력 
# 조건4. 코드마다 주석을 달것 

# ------------------------------------------------------------------------------------------------------------

