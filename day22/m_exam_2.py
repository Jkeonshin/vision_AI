# 종합 실습 ②. 사업장별 의무와 남은 날
# 목표: 사업장 다섯 곳의 적용 제도와 위험성평가 과태료 시작까지 남은 날을 계산해
#       날짜가 가까운 곳부터 준비 순서를 정리하고 문서 1절을 "확정" 상태로 반영한다.
# 할 일:
# ① data/sites.csv를 읽고 공사금액 빈 칸은 0으로 바꾼다
# ② 사업장마다 중처법 적용(5명 이상), 노사협의회 협의(30명 이상), 공시(500명 이상)를 O / X로 판정 (위험성평가는 전 사업장 O)
# ③ 위험성평가 과태료 시작일 판정 (50명 이상 또는 건설 50억 원 이상 -> 2027-01-01, 나머지 -> 2028-01-01)
# ④ 기준일부터 과태료 시작일까지 남은 날을 계산
# ⑤ 남은 날이 적은 순으로 정렬해 사업장·상시 근로자·남은 날·제도 수 출력
# ⑥ 남은 날이 30일 안인 사업장을 "이번 달 준비"로 출력
# ⑦ 결과를 그려 safety_note/day22/c2_site_duty.html로 저장하고, 문서 1절에 확정으로 넣기 (내 판단 한 문장)

"""출력 예
      사업장  상시 근로자  남은 날  제도 수
   A 물류센터     120    11     3
C 오피스텔 신축      35    11     3
    D 식품공장     610    11     4
   B 금속가공      42   376     3
  E 포장 작업장       4   376     1
이번 달 준비: ['A 물류센터', 'C 오피스텔 신축', 'D 식품공장']
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data와 safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(m_exam_2.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
df = pd.read_csv("data/sites.csv", encoding="utf-8-sig")  # 사업장 정보 CSV 불러오기
TODAY = pd.Timestamp("2026-12-21")                     # 기준일
FOLDER = os.path.join("safety_note", "day22")          # 산출물을 저장할 폴더 경로

# 1. ① 공사금액 빈 칸(NaN)은 0으로 채운다
df["공사금액(억)"] = df["공사금액(억)"].fillna(0)       # 빈 공사금액을 0으로 바꿔 숫자 비교 시 오류를 막는다

# 2. ②·③ 반복문으로 사업장별 제도 적용(O/X)과 위험성평가 과태료 시작일 판정
serious_law = []                                       # 중처법 적용 여부 (5명 이상)
risk_eval = []                                         # 위험성평가 적용 여부 (전 사업장)
council = []                                           # 노사협의회 협의 여부 (30명 이상)
disclosure = []                                        # 안전보건 공시 여부 (500명 이상)
start_dates = []                                       # 위험성평가 과태료 시작일 목록
duty_counts = []                                       # 사업장별 적용 제도 수 (O의 개수)

for i in range(len(df)):                               # 사업장 행을 하나씩 순회하며 판정한다
    row = df.loc[i]                                    # i번째 사업장 행 꺼내기
    workers = row["상시 근로자"]                        # 상시 근로자 수
    industry = row["업종"]                             # 업종 (물류/제조/건설)
    amount = row["공사금액(억)"]                        # 공사금액 (억 원)

    # ② 각 제도의 적용 여부를 "O" / "X"로 판정
    s_flag = "O" if workers >= 5 else "X"              # 상시 근로자 5명 이상이면 중처법 적용
    r_flag = "O"                                       # 위험성평가는 모든 사업장 적용
    c_flag = "O" if workers >= 30 else "X"             # 상시 근로자 30명 이상이면 노사협의회 협의 대상
    d_flag = "O" if workers >= 500 else "X"            # 상시 근로자 500명 이상이면 안전보건 공시 대상

    serious_law.append(s_flag)
    risk_eval.append(r_flag)
    council.append(c_flag)
    disclosure.append(d_flag)
    duty_counts.append([s_flag, r_flag, c_flag, d_flag].count("O"))  # 적용 제도 수 = "O"의 개수

    # ③ 위험성평가 과태료 시작일 판정 (50명 이상 또는 건설업 공사금액 50억 원 이상 -> 2027-01-01)
    if workers >= 50 or (industry == "건설" and amount >= 50):
        start_dates.append("2027-01-01")               # 우선 적용 대상
    else:
        start_dates.append("2028-01-01")               # 50인 미만 일반 사업장

# 판정 결과를 DataFrame의 새 열로 추가한다
df["중처법"] = serious_law
df["위험성평가"] = risk_eval
df["노사협의회"] = council
df["공시"] = disclosure
df["제도 수"] = duty_counts
df["과태료 시작일"] = pd.to_datetime(start_dates)       # 문자열 날짜 리스트를 datetime 열로 변환한다

# 3. ④ 기준일(TODAY)부터 과태료 시작일까지 남은 날 계산
df["남은 날"] = (df["과태료 시작일"] - TODAY).dt.days   # 날짜 차이에서 일(days) 단위 정수만 추출한다

# 4. ⑤ 남은 날이 적은 순으로 정렬해 사업장·상시 근로자·남은 날·제도 수 출력
df = df.sort_values("남은 날", kind="mergesort")        # 같은 남은 날일 때 원래 순서를 유지하도록 안정 정렬한다
print(df[["사업장", "상시 근로자", "남은 날", "제도 수"]].to_string(index=False))

# 5. ⑥ 남은 날이 30일 안인 사업장을 "이번 달 준비"로 출력
this_month = list(df[df["남은 날"] <= 30]["사업장"])    # 남은 날이 30일 이하인 사업장 이름 목록 추출
print("이번 달 준비:", this_month)                      # 이번 달 준비 대상 사업장 출력

# 6. ⑦ 결과를 px.bar로 그려 safety_note/day22/c2_site_duty.html로 저장하고 문서 1절에 확정으로 넣기
df["구분"] = [                                         # 30일 이내 준비 대상과 여유 사업장을 색으로 구분한다
    "이번 달 준비 (30일 이내)" if d <= 30 else "내년 이후 준비"
    for d in df["남은 날"]
]
df["표시"] = [                                         # 막대 위에 "남은 날(제도 수)"을 함께 표시한다
    f"{d}일 (제도 {c}개)" for d, c in zip(df["남은 날"], df["제도 수"])
]

fig = px.bar(                                          # 사업장별 과태료 시작까지 남은 날 막대그래프 생성
    df,
    x="사업장",                                        # X축: 사업장 (남은 날 오름차순)
    y="남은 날",                                       # Y축: 과태료 시작일까지 남은 일수
    color="구분",                                      # 준비 시급도에 따른 막대 색상 구분
    text="표시",                                       # 막대 위 텍스트 표시
    color_discrete_map={
        "이번 달 준비 (30일 이내)": "#E05A47",         # 긴급 준비 대상: 빨강
        "내년 이후 준비": "#5D77FB",                   # 여유 사업장: 파랑
    },
    title=f"사업장별 위험성평가 과태료까지 남은 날 (기준일 {TODAY.strftime('%Y-%m-%d')} · 이번 달 준비 {len(this_month)}곳)",
)
fig.add_hline(                                         # 30일 기준선을 점선으로 표시한다
    y=30,
    line_dash="dash",
    line_color="#E05A47",
    annotation_text="이번 달 준비 기준 (30일)",
)
fig.update_traces(textposition="outside")              # 텍스트를 막대 바깥쪽 위에 표시한다
fig.update_layout(width=950, height=450)               # 그래프 크기 설정

os.makedirs(FOLDER, exist_ok=True)                     # safety_note/day22 폴더가 없으면 생성한다
fig.write_html(os.path.join(FOLDER, "c2_site_duty.html"))  # safety_note/day22/c2_site_duty.html로 저장

# 문서 1절에 함께 넣을 요약 표 준비 (날짜를 YYYY-MM-DD 문자열로 깔끔하게 표시)
report_table = df[
    ["사업장", "업종", "상시 근로자", "중처법", "위험성평가", "노사협의회", "공시", "과태료 시작일", "남은 날", "제도 수"]
].copy()
report_table["과태료 시작일"] = report_table["과태료 시작일"].dt.strftime("%Y-%m-%d")

opinion = (                                            # 문서 1절 확정 판단 한 문장
    f"과태료 시작까지 11일 남은 {this_month} 3곳을 이번 달 최우선으로 준비하고, "
    "특히 적용 제도가 4개인 D 식품공장(공시 포함)부터 집중 점검한다."
)
add_section(1, "확정", table=report_table, fig=fig, opinion=opinion)  # 문서 1절을 "확정"으로 반영한다
