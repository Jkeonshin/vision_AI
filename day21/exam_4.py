"""
실습. 경보 흐름 구간 분석
① 시각 열 다섯 개를 날짜·시각으로 변환
② 경보마다 감지→알림, 알림→확인, 확인→조치 걸린 시간(초) 열 세 개 만들기
③ 구간별 평균과 최대 출력
④ 가장 오래 걸린 구간을 관리자 보고 한 줄로 출력
⑤ 결과를 그려 out/p4_alert_gap.html로 저장하고, 문서 5절에 초안으로 넣기 (내 판단 한 문장)
확인: 감지→알림 평균 7.4초, 알림→확인 73.8초, 확인→조치 352.5초
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")
time_cols = ["감지시각", "판정시각", "알림시각", "확인시각", "조치완료시각"]
segments = {"감지→알림": ("감지시각", "알림시각"), "알림→확인": ("알림시각", "확인시각"),
            "확인→조치": ("확인시각", "조치완료시각")}

# 여기에 코드를 작성하세요
# ① 시각 열 다섯 개를 문자열에서 날짜·시각(datetime) 형식으로 변환한다
for col in time_cols:                               # for문으로 time_cols의 시각 열 이름을 하나씩 꺼낸다
    df[col] = pd.to_datetime(df[col])               # pd.to_datetime()으로 글자 시각을 계산 가능한 날짜·시각 형식으로 바꾼다

# ② 경보마다 세 구간(감지→알림, 알림→확인, 확인→조치)의 걸린 시간(초) 열을 만든다
for name, (start, end) in segments.items():         # segments.items()로 구간 이름과 (시작 열, 끝 열) 쌍을 꺼낸다
    df[name] = (df[end] - df[start]).dt.total_seconds()  # 두 시각의 차이를 구한 뒤 .dt.total_seconds()로 초 단위 숫자로 바꾼다

# ③ 구간별 평균과 최대 시간을 계산해 출력하고, 그래프용 딕셔너리에도 저장한다
means = {}                                          # 구간별 평균 시간(초)을 담아 둘 빈 딕셔너리
maxes = {}                                          # 구간별 최대 시간(초)을 담아 둘 빈 딕셔너리
for name in segments:                               # 세 구간 이름을 순서대로 꺼내 반복한다
    avg_sec = round(df[name].mean(), 1)             # mean()으로 구간 평균을 구하고 round(..., 1)로 소수 첫째 자리까지 반올림한다
    max_sec = round(df[name].max(), 1)              # max()로 구간 최대값을 구하고 round(..., 1)로 소수 첫째 자리까지 반올림한다
    means[name] = avg_sec                           # 딕셔너리 means에 {구간 이름: 평균 초} 형태로 저장한다
    maxes[name] = max_sec                           # 딕셔너리 maxes에 {구간 이름: 최대 초} 형태로 저장한다
    print(f"{name} 평균 {avg_sec}초 / 최대 {max_sec}초")  # f-string으로 구간별 평균과 최대를 출력한다

# ④ 가장 오래 걸린 구간을 찾아 관리자 보고 한 줄로 출력한다
slowest = max(means, key=means.get)                 # max(means, key=means.get)으로 평균 시간이 가장 큰 구간 이름(키)을 찾는다
print(f"[관리자 보고] 가장 오래 걸린 구간은 '{slowest}'(평균 {means[slowest]}초)로 사람이 맡은 구간이다.")  # 최종 보고 문장 출력

# ⑤ 결과를 막대 그래프(px.bar)로 그려 out/p4_alert_gap.html로 저장하고, 문서 5절에 초안으로 넣는다
chart_df = pd.DataFrame(                            # 그래프를 그리기 위해 구간별 평균·최대 데이터를 표(DataFrame)로 정리한다
    {
        "구간": list(means.keys()),                 # x축: 구간 이름 3개 ("감지→알림", "알림→확인", "확인→조치")
        "평균(초)": list(means.values()),           # y축: 각 구간의 평균 걸린 시간(초)
        "최대(초)": list(maxes.values()),           # 참고용: 각 구간의 최대 걸린 시간(초)
    }
)
fig = px.bar(                                       # plotly.express의 px.bar()로 구간별 평균 시간 막대 그래프를 만든다
    chart_df,                                       # 그래프에 쓸 데이터프레임
    x="구간",                                        # x축에 구간 이름 배치
    y="평균(초)",                                    # y축에 평균 걸린 시간(초) 배치
    text_auto=True,                                 # text_auto=True: 막대 위에 평균 초 숫자를 자동으로 표시한다
    hover_data=["최대(초)"],                         # 마우스를 올리면 최대(초) 값도 함께 보여 준다
    title=f"경보 흐름 구간별 평균 소요 시간 (가장 느린 구간: {slowest} {means[slowest]}초)",  # 그래프 제목 설정
)
fig.update_layout(                                  # update_layout()으로 축 제목을 다듬는다
    xaxis_title="경보 처리 구간",                     # x축 제목 설정
    yaxis_title="평균 소요 시간 (초)",                # y축 제목 설정
)

os.makedirs("out", exist_ok=True)                   # os.makedirs()로 out 폴더를 만든다 (이미 있어도 오류 없이 통과)
fig.write_html("out/p4_alert_gap.html")             # write_html()로 그래프를 HTML 파일로 저장한다

# 문서 5절("경보 확인 시간 점검")에 초안으로 그래프와 내 판단 한 문장을 넣는다
opinion = (                                         # 문서 5절에 들어갈 내 판단 한 문장을 작성한다
    f"전체 12건 분석 결과 시스템 구간('감지→알림')은 평균 {means['감지→알림']}초로 빠른 반면, "
    f"사람이 맡은 '{slowest}' 구간이 평균 {means[slowest]}초로 가장 길어 현장 대응 절차를 우선 개선해야 한다."
)
add_section(5, "초안", fig=fig, opinion=opinion)     # daily_report의 add_section()으로 5절을 '초안' 상태로 보고서 HTML에 반영한다
