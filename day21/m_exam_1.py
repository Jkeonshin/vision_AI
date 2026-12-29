# 종합실습 1. 늦은 경보 분석
# ① 경보마다 알림→확인 걸린 시간(초) 계산
# ② 기준 30, 60, 120초마다 늦은 경보 수 출력
# ③ 기준 60초로 늦은 경보의 ID·구역·확인자·초 출력
# ④ 확인자별 늦은 건수 출력 (0건인 확인자도 0으로)
# ⑤ 늦은 비율과 가장 많이 늦은 확인자로 관리자 보고 출력
# ⑥ 결과를 그려 out/c1_late_alerts.html로 저장하고, 문서 5절에 확정으로 넣기 (내 판단 한 문장)

import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")
LIMIT = 60                                             # 알림 후 60초 안에 확인
tests = [30, 60, 120]

# 여기에 코드를 작성하세요
# ① 경보마다 알림→확인 걸린 시간(초) 계산
df["알림시각"] = pd.to_datetime(df["알림시각"])          # pd.to_datetime()으로 알림시각 문자열을 날짜·시각 형식으로 변환한다
df["확인시각"] = pd.to_datetime(df["확인시각"])          # pd.to_datetime()으로 확인시각 문자열을 날짜·시각 형식으로 변환한다
df["확인까지(초)"] = (df["확인시각"] - df["알림시각"]).dt.total_seconds()  # 두 시각의 차이를 .dt.total_seconds()로 초 단위 숫자로 계산한다

# ② 기준 30, 60, 120초마다 늦은 경보 수 출력
print("=== 기준별 늦은 경보 수 ===")
for sec in tests:                                      # tests([30, 60, 120])에서 기준 초를 하나씩 꺼내 반복한다
    cnt = int((df["확인까지(초)"] > sec).sum())          # 기준 초보다 오래 걸린(>) 행의 개수를 .sum()으로 센다
    print(f"기준 {sec}초 초과: {cnt}건")                # f-string으로 기준별 늦은 경보 건수를 출력한다

# ③ 기준 60초(LIMIT)로 늦은 경보의 ID·구역·확인자·초 출력
late = df[df["확인까지(초)"] > LIMIT]                   # 조건(확인까지(초) > LIMIT)으로 60초를 넘긴 늦은 경보 행만 골라낸다
print(f"\n=== 기준 {LIMIT}초 초과 늦은 경보 ({len(late)}건) ===")
print(late[["경보ID", "구역", "확인자", "확인까지(초)"]].to_string(index=False))  # 필요한 4개 열만 깔끔하게 출력한다

# ④ 확인자별 늦은 건수 출력 (0건인 확인자도 0으로 표시)
names = sorted(df["확인자"].unique())                  # unique()로 중복 없는 확인자 목록을 뽑고 sorted()로 가나다순 정렬한다
by_person = {}                                         # 확인자별 늦은 건수를 담아 둘 빈 딕셔너리
print("\n=== 확인자별 늦은 경보 수 ===")
for name in names:                                     # 모든 확인자 이름을 순서대로 꺼내 반복한다
    cnt = int((late["확인자"] == name).sum())           # 늦은 경보 표(late)에서 해당 확인자 이름과 같은 행 수를 .sum()으로 센다 (없으면 0)
    by_person[name] = cnt                              # 딕셔너리에 {확인자: 늦은 건수} 형태로 저장한다
    print(f"- {name}: {cnt}건")                        # 0건인 확인자도 빠짐없이 출력한다

# ⑤ 늦은 비율과 가장 많이 늦은 확인자로 관리자 보고 출력
late_rate = round(len(late) / len(df) * 100, 1)        # 전체 경보 중 늦은 경보의 비율(%)을 소수 첫째 자리까지 구한다
top_person = max(by_person, key=by_person.get)         # max(..., key=by_person.get)으로 늦은 건수가 가장 많은 확인자를 찾는다
report = (                                             # 사람 탓이 아니라 근무 시간대 알림 방식을 점검하자는 보고 문장을 만든다
    f"전체 {len(df)}건 중 {len(late)}건({late_rate}%)이 {LIMIT}초를 초과했고 "
    f"'{top_person}' 담당 시간대에 {by_person[top_person]}건으로 가장 많으므로, "
    "개인 책임이 아닌 해당 근무 시간대의 알림 전달 방식과 교대 공백을 점검해야 한다."
)
print(f"\n[관리자 보고] {report}")                      # 관리자 보고 한 줄을 출력한다

# ⑥ 결과를 막대 그래프로 그려 out/c1_late_alerts.html로 저장하고, 문서 5절에 확정으로 넣는다
df["상태"] = ["늦음" if sec > LIMIT else "정상" for sec in df["확인까지(초)"]]  # 60초 초과 여부에 따라 막대 색상을 나눌 "상태" 열을 만든다
fig = px.bar(                                          # plotly.express의 px.bar()로 경보별 확인 소요 시간 막대 그래프를 그린다
    df,                                                # 그래프에 사용할 데이터프레임
    x="경보ID",                                        # x축: 경보 ID (A-0001 ~ A-0012)
    y="확인까지(초)",                                   # y축: 알림 후 확인까지 걸린 시간(초)
    color="상태",                                       # color: "늦음"과 "정상"을 다른 색으로 구분한다
    color_discrete_map={"늦음": "#E53935", "정상": "#5D77FB"},  # color_discrete_map으로 늦음=빨강, 정상=파랑 색상을 직접 지정한다
    text_auto=True,                                    # 막대 위에 소요 시간(초) 숫자를 자동으로 표시한다
    hover_data=["구역", "확인자"],                      # 마우스를 올리면 구역과 확인자 정보도 함께 보여 준다
    title=f"경보별 알림→확인 소요 시간 (기준 {LIMIT}초 초과 {len(late)}건 / {late_rate}%)",  # 그래프 제목 설정
)
fig.add_hline(                                         # add_hline()으로 기준선(60초)을 가로 점선으로 추가한다
    y=LIMIT,                                           # 기준선 높이: 60초
    line_dash="dash",                                  # 점선 스타일 지정
    line_color="#E53935",                              # 기준선 색상 지정
    annotation_text=f"확인 기준 ({LIMIT}초)",            # 기준선 위에 안내 문구 표시
)
fig.update_layout(                                     # update_layout()으로 축 제목과 범례 제목을 정리한다
    xaxis_title="경보 ID",                              # x축 제목
    yaxis_title="확인까지 걸린 시간 (초)",                # y축 제목
    legend_title="판정",                                # 범례 제목
)

os.makedirs("out", exist_ok=True)                      # os.makedirs()로 out 폴더를 만든다 (이미 있어도 오류 없이 통과)
fig.write_html("out/c1_late_alerts.html")              # write_html()로 그래프를 HTML 파일로 저장한다

# 문서 5절("경보 확인 시간 점검")에 확정 상태로 그래프와 내 판단 한 문장을 넣는다
add_section(5, "확정", fig=fig, opinion=report)         # daily_report의 add_section()으로 5절을 '확정' 상태로 보고서 HTML에 반영한다
