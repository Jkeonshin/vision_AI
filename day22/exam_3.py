# 실습. 늦은 조치와 위험성평가 재검토 구역
# 목표. 11월 경보 기록에서 조치가 24시간을 넘긴 경보와 실제 위험이 3건 이상 나온 구역을 찾는다
# 문제
# 왜 하나 조치하지 않은 경보와 늦은 경보는 재판에서 "알고도 두었다"는 기록이 된다. 사고가 나기 전에 먼저 찾는다
# 사용할 것 pd.read_csv(parse_dates=), 조건으로 행 고르기, (열 - 열).dt.total_seconds(), isna(), groupby(...).size(), px.bar, add_section
# ① 판정별 경보 수 출력
# ② 실제 위험 경보만 골라, 조치까지 걸린 시간(시간 단위, 소수 첫째 자리)을 새 열로 계산
# ③ 조치가 24시간을 넘긴 경보의 ID와 걸린 시간 출력
# ④ 조치 완료 시각이 빈 칸인 미조치 경보의 ID 출력
# ⑤ 구역별 실제 위험 수를 세고, 3건 이상인 구역을 "위험성평가 재검토 대상"으로 출력
# ⑥ 결과를 그려 out/p3_open_alerts.html로 저장하고, 문서 3절에 초안으로 넣기 (내 판단 한 문장)
# 확인: 24시간 초과 2건(A-1110 46.4시간, A-1117 26.9시간), 미조치 3건, 재검토 대상 A동 프레스·C동 지게차 통로·D동 출하장

"""
출력 예
{'실제 위험': 15, '오탐': 6, '판단 보류': 2, '미확인': 1}
24시간 초과: [('A-1110', 46.4), ('A-1117', 26.9)]
미조치: ['A-1108', 'A-1115', 'A-1124']
{'A동 프레스': 4, 'B동 적재구역': 2, 'C동 지게차 통로': 6, 'D동 출하장': 3}
위험성평가 재검토 대상: ['A동 프레스', 'C동 지게차 통로', 'D동 출하장']
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 safety_note와 out이 항상 같은 위치에 저장되게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(exam_3.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # safety_note\day22와 out이 C:\workspace 아래에 저장되도록 이동

# 주어진 데이터 (작업 경로에 상관없이 alerts_nov.csv를 찾아 읽는다)
csv_candidates = [
    "data/alerts_nov.csv",                             # C:\workspace\data\alerts_nov.csv
    os.path.join(base_dir, "data", "alerts_nov.csv"),  # exam_3.py 폴더 기준 data/alerts_nov.csv
    os.path.join(base_dir, "alerts_nov.csv"),          # exam_3.py와 같은 폴더의 alerts_nov.csv
]
csv_path = next((p for p in csv_candidates if os.path.exists(p)), csv_candidates[-1])
df = pd.read_csv(csv_path, encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])
LIMIT_HOURS = 24                                       # 조치 기한 (시간)
REVIEW_COUNT = 3                                       # 위험성평가 재검토 기준 (건)

# 여기에 코드를 작성하세요

# 1. ① 판정별 경보 수 출력
verdict_counts = {k: int(v) for k, v in df["판정"].value_counts().items()}  # 판정별 건수를 세어 기본 int 딕셔너리로 변환한다
print(verdict_counts)                                  # 판정별 경보 수 딕셔너리 출력

# 2. ② 실제 위험 경보만 골라, 조치까지 걸린 시간(시간 단위, 소수 첫째 자리)을 새 열로 계산
real = df[df["판정"] == "실제 위험"].copy()            # 판정이 "실제 위험"인 행만 골라 복사본 DataFrame을 만든다
real["걸린시간"] = (                                   # (조치완료시각 - 발생시각)을 초 단위로 바꾼 뒤 3600으로 나눠 시간 단위로 계산한다
    (real["조치완료시각"] - real["발생시각"]).dt.total_seconds() / 3600
).round(1)                                             # 소수 첫째 자리까지 반올림한다

# 3. ③ 조치가 24시간을 넘긴 경보의 ID와 걸린 시간 출력
over = real[real["걸린시간"] > LIMIT_HOURS]            # 걸린시간이 24시간(LIMIT_HOURS)을 초과한 행만 고른다
over_list = [                                          # (경보ID, 걸린시간) 튜플 리스트로 정리한다
    (row["경보ID"], float(row["걸린시간"]))
    for _, row in over.iterrows()
]
print("24시간 초과:", over_list)                       # 24시간 초과 경보 목록 출력

# 4. ④ 조치 완료 시각이 빈 칸인 미조치 경보의 ID 출력
unhandled = list(real[real["조치완료시각"].isna()]["경보ID"])  # isna()로 조치완료시각이 비어 있는 실제 위험 경보의 ID를 뽑는다
print("미조치:", unhandled)                            # 미조치 경보 ID 목록 출력

# 5. ⑤ 구역별 실제 위험 수를 세고, 3건 이상인 구역을 "위험성평가 재검토 대상"으로 출력
zone_counts = real.groupby("구역").size()              # groupby().size()로 구역별 실제 위험 경보 건수를 센다
zone_dict = {k: int(v) for k, v in zone_counts.items()}  # 구역별 건수를 기본 int 딕셔너리로 변환한다
print(zone_dict)                                       # 구역별 실제 위험 수 출력

review_zones = list(zone_counts[zone_counts >= REVIEW_COUNT].index)  # 실제 위험이 3건(REVIEW_COUNT) 이상인 구역 이름만 뽑는다
print("위험성평가 재검토 대상:", review_zones)          # 위험성평가 재검토 대상 구역 출력

# 6. ⑥ 결과를 px.bar로 그려 out/p3_open_alerts.html로 저장하고 문서 3절에 초안으로 넣기
chart_df = zone_counts.reset_index(name="실제 위험 건수")  # 막대그래프용 DataFrame으로 변환한다
chart_df["구분"] = [                                   # 3건 이상이면 "재검토 대상", 미만이면 "관찰 유지"로 색 구분 열을 만든다
    "재검토 대상" if cnt >= REVIEW_COUNT else "관찰 유지"
    for cnt in chart_df["실제 위험 건수"]
]

fig = px.bar(                                          # 구역별 실제 위험 건수를 막대그래프로 그린다
    chart_df,
    x="구역",                                          # X축: 구역 이름
    y="실제 위험 건수",                                # Y축: 실제 위험 경보 건수
    color="구분",                                      # 재검토 대상 여부에 따라 막대 색상 구분
    text="실제 위험 건수",                             # 막대 위에 건수 숫자 표시
    color_discrete_map={"재검토 대상": "#E05A47", "관찰 유지": "#5D77FB"},  # 재검토 대상은 빨강, 관찰 유지는 파랑
    title=f"11월 구역별 실제 위험 경보 현황 (24시간 초과 {len(over_list)}건 · 미조치 {len(unhandled)}건)",
)
fig.add_hline(                                         # 위험성평가 재검토 기준선(3건)을 점선으로 추가한다
    y=REVIEW_COUNT,
    line_dash="dash",
    line_color="#E05A47",
    annotation_text=f"재검토 기준 ({REVIEW_COUNT}건)",
)
fig.update_traces(textposition="outside")              # 건수 숫자를 막대 바깥쪽 위에 표시한다
fig.update_layout(width=900, height=450)               # 그래프 가로·세로 크기 설정

os.makedirs("out", exist_ok=True)                      # out 폴더가 없으면 생성한다
fig.write_html("out/p3_open_alerts.html")              # 완성된 그래프를 out/p3_open_alerts.html로 저장한다

opinion = (                                            # 문서 3절에 넣을 내 판단 한 문장
    f"미조치 경보 {len(unhandled)}건({', '.join(unhandled)})을 즉시 처리하고, "
    f"24시간 초과 경보 {len(over_list)}건의 지연 원인을 점검하며 "
    f"{', '.join(review_zones)} 구역의 위험성평가를 재검토해야 한다."
)
add_section(3, "초안", fig=fig, opinion=opinion)       # daily_report의 add_section()으로 문서 3절에 초안으로 넣는다


