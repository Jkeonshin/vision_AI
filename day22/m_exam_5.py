# 종합 실습 ⑤. 영상 보관 기간 정하기
# 목표: 과거 사건 8건의 접수 지연과 영상 요청 지연을 바탕으로, 보관 기간별(7·14·30·60일)
#       남는 사건 수와 저장 용량을 비교해 적정 보관 기간을 근거로 정하고 문서 5절을 "확정"한다.
# 할 일:
# ① 사건마다 접수 지연(접수일 - 발생일)과 요청 지연(영상 요청일 - 발생일)을 일 단위로 계산해 출력
# ② 보관 기간 7, 14, 30, 60일마다 '보존 절차 없음'일 때 남는 사건 수(요청 지연 <= 기간)를 센다
# ③ 같은 기간에서 '접수 즉시 보존' 표시를 할 때 남는 사건 수(접수 지연 <= 기간)를 센다
# ④ 기간마다 저장 용량 = 기간 * 하루 용량(GB)을 계산
# ⑤ 실험표를 출력하고 safety_note/day22/retention_plan.csv로 저장
# ⑥ 접수 즉시 보존으로 8건이 모두 남는 가장 짧은 기간과, 보존 절차 없이 모두 남는 가장 짧은 기간을 출력
# ⑦ 관리자 보고 두 줄 출력
# ⑧ 결과를 그려 safety_note/day22/c5_retention_plan.html로 저장하고, 문서 5절에 확정으로 넣기 (내 판단 한 문장)

"""출력 예
      사건  접수 지연  요청 지연
  지게차 접촉      0      1
     넘어짐      1      5
 끼임 아차사고      0      9
  낙하물 부상      1     12
요통 산재 신청      9     26
차량 접촉 민원      1     27
     손 베임      0      1
 협력업체 부상      3     41
기간(일)  보존 절차 없음  접수 즉시 보존  용량(GB)
    7        3        7     952
   14        5        8    1904
   30        7        8    4080
   60        8        8    8160
접수 즉시 보존: 14 일 / 보존 절차 없음: 60 일
[관리자 보고]
보존 절차 없이 사건 영상을 모두 남기려면 60일(8160GB)이 필요하다.
사고·민원 접수 즉시 보존 표시를 하면 14일 보관으로도 8건이 모두 남는다.
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data와 safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(m_exam_5.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
df = pd.read_csv(
    "data/incidents.csv",
    encoding="utf-8-sig",
    parse_dates=["발생일", "접수일", "영상 요청일"],    # 날짜 열 3개를 datetime으로 파싱한다
)
periods = [7, 14, 30, 60]                              # 보관 기간 후보 (일)
DAY_GB = 136                                           # 카메라 4대 하루 녹화 용량 (GB)
FOLDER = os.path.join("safety_note", "day22")          # 산출물을 저장할 폴더 경로

# 1. ① 사건마다 접수 지연(접수일 - 발생일)과 요청 지연(영상 요청일 - 발생일)을 일 단위로 계산해 출력
df["접수 지연"] = (df["접수일"] - df["발생일"]).dt.days      # 발생일부터 접수까지 걸린 일수
df["요청 지연"] = (df["영상 요청일"] - df["발생일"]).dt.days  # 발생일부터 영상 요청까지 걸린 일수
print(df[["사건", "접수 지연", "요청 지연"]].to_string(index=False))

# 2. ②·③·④ 보관 기간 후보마다 남는 사건 수와 저장 용량 집계
rows = []                                              # 기간별 실험 결과를 담을 리스트
for p in periods:                                      # 7, 14, 30, 60일 순서대로 반복한다
    keep_without = int((df["요청 지연"] <= p).sum())    # ② 보존 절차 없음: 요청 지연이 기간 이하인 사건 수
    keep_with = int((df["접수 지연"] <= p).sum())       # ③ 접수 즉시 보존: 접수 지연이 기간 이하인 사건 수
    capacity = p * DAY_GB                              # ④ 저장 용량 = 기간 * 하루 용량(GB)
    rows.append({
        "기간(일)": p,
        "보존 절차 없음": keep_without,
        "접수 즉시 보존": keep_with,
        "용량(GB)": capacity,
    })

plan = pd.DataFrame(rows)                              # 기간별 실험표 DataFrame 생성

# 3. ⑤ 실험표를 출력하고 safety_note/day22/retention_plan.csv로 저장
print(plan.to_string(index=False))                     # 실험표 출력
os.makedirs(FOLDER, exist_ok=True)                     # safety_note/day22 폴더가 없으면 생성한다
plan.to_csv(os.path.join(FOLDER, "retention_plan.csv"), index=False, encoding="utf-8-sig")  # CSV 저장

# 4. ⑥ 8건이 모두 남는 가장 짧은 기간 찾기 (접수 즉시 보존 vs 보존 절차 없음)
total = len(df)                                        # 전체 사건 수 (8건)
min_with = int(plan[plan["접수 즉시 보존"] == total]["기간(일)"].iloc[0])      # 접수 즉시 보존 최소 기간 (14일)
min_without = int(plan[plan["보존 절차 없음"] == total]["기간(일)"].iloc[0])   # 보존 절차 없음 최소 기간 (60일)
print(f"접수 즉시 보존: {min_with} 일 / 보존 절차 없음: {min_without} 일")

# 5. ⑦ 관리자 보고 두 줄 출력
gb_without = int(plan[plan["기간(일)"] == min_without]["용량(GB)"].iloc[0])    # 60일 보관 시 필요 용량 (8160GB)
print("[관리자 보고]")
print(f"보존 절차 없이 사건 영상을 모두 남기려면 {min_without}일({gb_without}GB)이 필요하다.")
print(f"사고·민원 접수 즉시 보존 표시를 하면 {min_with}일 보관으로도 {total}건이 모두 남는다.")

# 6. ⑧ melt와 px.line으로 그래프를 그려 safety_note/day22/c5_retention_plan.html로 저장하고 문서 5절 확정
melted = plan.melt(                                    # 두 방식 열을 세로형(long format)으로 변환해 꺾은선그래프에 넣는다
    id_vars="기간(일)",                                # X축 기준 열 유지
    value_vars=["보존 절차 없음", "접수 즉시 보존"],    # 비교할 두 방식 열
    var_name="방식",                                   # 범례 열 이름
    value_name=f"남는 사건 (건, {total}건 중)",        # Y축 열 이름 (예시 이미지와 동일)
)

fig = px.line(                                         # 보관 기간별 남는 사건 수를 꺾은선그래프로 그린다
    melted,
    x="기간(일)",                                      # X축: 보관 기간(일)
    y=f"남는 사건 (건, {total}건 중)",                 # Y축: 남는 사건 수
    color="방식",                                      # 방식별 색상 구분 (보존 절차 없음 / 접수 즉시 보존)
    markers=True,                                      # 각 기간 지점에 점(마커) 표시
    title=f"보관 기간별 남는 사건 영상 - 접수 즉시 보존이면 {min_with}일로 충분",
)
fig.update_layout(width=950, height=450)               # 그래프 크기 설정

fig.write_html(os.path.join(FOLDER, "c5_retention_plan.html"))  # safety_note/day22/c5_retention_plan.html로 저장

opinion = (                                            # 문서 5절 확정 판단 한 문장
    f"사고·민원 접수 즉시 보존 표시 절차를 도입하면 기본 보관 기간을 {min_with}일({min_with * DAY_GB}GB)로 줄여도 "
    f"사건 영상 {total}건을 모두 보존하면서 불필요한 개인정보 보관과 저장 용량을 크게 줄일 수 있다."
)
add_section(5, "확정", table=plan, fig=fig, opinion=opinion)  # 문서 5절을 "확정"으로 반영한다
