"""
종합실습 3. 체류 시간 기준 실험표 만들기
① 기록마다 체류 시간(초) 계산
② 기준 2, 4, 5, 6, 8, 10초마다 경보·정탐·오탐·미탐 수 계산
③ 미탐 0이면 "사용 가능", 아니면 "제외"
④ 사용 가능한 기준 중 오탐이 가장 적은 값을 선택
⑤ safety_note/day21/stay_log.csv에 저장
⑥ 어느 기준에서도 남는 오탐 기록과 그 메모를 출력하고, 시간 기준만으로 해결할 수 없는 이유를 보고
⑦ 결과를 그려 safety_note/day21/c3_stay_experiment.html로 저장하고, 문서 4절에 확정으로 넣기 (내 판단 한 문장)
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/zone_stay.csv", encoding="utf-8-sig")  # 검토 결과 = 관리자가 영상을 보고 정한 정답
limits = [2, 4, 5, 6, 8, 10]
FOLDER = os.path.join("safety_note", "day21")

# 여기에 코드를 작성하세요
# ① 기록마다 진입시각과 이탈시각을 날짜·시각으로 변환하고 체류 시간(초)을 계산한다
df["진입시각"] = pd.to_datetime(df["진입시각"])          # pd.to_datetime()으로 진입시각 문자열을 날짜·시각으로 변환한다
df["이탈시각"] = pd.to_datetime(df["이탈시각"])          # pd.to_datetime()으로 이탈시각 문자열을 날짜·시각으로 변환한다
df["체류(초)"] = (df["이탈시각"] - df["진입시각"]).dt.total_seconds()  # 두 시각의 차이를 .dt.total_seconds()로 초 단위 숫자로 계산한다

# ② 기준 2, 4, 5, 6, 8, 10초마다 경보·정탐·오탐·미탐 수를 계산하고 ③ 사용 가능 여부를 판정한다
rows = []                                              # 기준별 실험 결과(딕셔너리)를 모아 둘 빈 리스트
for limit in limits:                                   # limits([2, 4, 5, 6, 8, 10])에서 기준 초를 하나씩 꺼내 반복한다
    alert = df["체류(초)"] >= limit                     # 체류 시간이 기준 이상(>=)이면 True(경보 발생)인 불리언 시리즈를 만든다
    is_danger = df["검토 결과"] == "위험"               # 실제 정답("검토 결과")이 "위험"이면 True
    is_normal = df["검토 결과"] == "정상"               # 실제 정답("검토 결과")이 "정상"이면 True

    alert_cnt = int(alert.sum())                       # sum()으로 경보가 울린 총 건수를 센다
    tp = int((alert & is_danger).sum())                # 정탐: 경보가 울렸고(&) 실제 위험인 건수
    fp = int((alert & is_normal).sum())                # 오탐: 경보가 울렸지만(&) 실제 정상인 건수
    fn = int((~alert & is_danger).sum())               # 미탐: 경보가 안 울렸는데(~alert) 실제 위험인 건수 (~는 True/False 뒤집기)
    status = "사용 가능" if fn == 0 else "제외"         # 미탐이 0건이면 "사용 가능", 1건 이상이면 "제외"로 판정한다

    print(f"기준 {limit}초 경보 {alert_cnt} 정탐 {tp} 오탐 {fp} 미탐 {fn} {status}")  # 기준별 실험 결과 출력
    rows.append({                                      # 실험표 데이터프레임으로 만들기 위해 딕셔너리로 저장한다
        "기준(초)": limit,
        "경보": alert_cnt,
        "정탐": tp,
        "오탐": fp,
        "미탐": fn,
        "판정": status,
    })

exp_df = pd.DataFrame(rows)                            # 실험 결과 리스트를 데이터프레임(실험표)으로 변환한다

# ④ 사용 가능한 기준 중 오탐이 가장 적은 값을 선택한다
usable = exp_df[exp_df["판정"] == "사용 가능"]          # 판정이 "사용 가능"(미탐 0건)인 행만 골라낸다
best = usable.sort_values(["오탐", "기준(초)"]).iloc[0]  # sort_values()로 오탐이 가장 적은 행을 맨 위로 정렬해 첫 행을 고른다
best_limit = int(best["기준(초)"])                      # 선택된 최적 기준 초(5)
best_fp = int(best["오탐"])                            # 선택된 기준의 오탐 건수(1)
best_fn = int(best["미탐"])                            # 선택된 기준의 미탐 건수(0)
print(f"선택: {best_limit}초 (오탐 {best_fp}건, 미탐 {best_fn}건)")  # 최종 선택 결과 출력

# ⑤ 체류 시간 실험 기록을 safety_note/day21/stay_log.csv에 저장한다
os.makedirs(FOLDER, exist_ok=True)                     # os.makedirs()로 저장 폴더를 만든다 (이미 있어도 오류 없이 통과)
exp_df.to_csv(os.path.join(FOLDER, "stay_log.csv"), index=False, encoding="utf-8-sig")  # 한글 깨짐 없이 CSV 저장

# ⑥ 어느 기준(최대 기준 10초 포함)에서도 남는 오탐 기록과 메모를 출력하고 관리자 보고를 출력한다
remain_fp = df[(df["체류(초)"] >= max(limits)) & (df["검토 결과"] == "정상")]  # 가장 긴 기준(10초) 이상 머문 정상 작업(남는 오탐) 찾기
for _, row in remain_fp.iterrows():                    # 남는 오탐 행을 하나씩 꺼내 기록ID·체류(초)·메모를 출력한다
    print(f"남는 오탐: {row['기록ID']} {row['체류(초)']} 초 {row['메모']}")

report = "허가된 점검처럼 오래 머무는 정상 작업은 시간 기준으로 거를 수 없어 작업 허가 목록과 함께 판정해야 한다."
print(f"[관리자 보고] {report}")                        # 시간 기준만으로 해결할 수 없는 이유를 관리자 보고 한 줄로 출력한다

# ⑦ melt()로 오탐·미탐 열을 세로로 녹여 px.line()으로 그린 뒤 HTML로 저장하고 문서 4절에 확정으로 넣는다
melted = exp_df.melt(                                  # melt()로 넓은 표(오탐, 미탐 열)를 그래프용 긴 표(종류, 건수 열)로 변환한다
    id_vars="기준(초)",                                # 그대로 유지할 기준 열: 기준(초)
    value_vars=["오탐", "미탐"],                        # 세로로 합칠 값 열: 오탐, 미탐
    var_name="종류",                                   # 합쳐진 열 이름을 담을 새 열 이름: 종류
    value_name="건수",                                 # 숫자를 담을 새 열 이름: 건수
)
fig = px.line(                                         # plotly.express의 px.line()으로 꺾은선 그래프를 그린다
    melted,                                            # melt()로 만든 데이터프레임
    x="기준(초)",                                      # x축: 기준(초)
    y="건수",                                          # y축: 건수
    color="종류",                                      # color: "오탐"(파랑)과 "미탐"(빨강) 선을 색으로 구분
    markers=True,                                      # markers=True: 각 기준 지점에 동그란 점 표시
    title="체류 기준에 따른 오탐·미탐",                  # 예시 이미지와 동일한 그래프 제목
)
fig.write_html(os.path.join(FOLDER, "c3_stay_experiment.html"))  # write_html()로 그래프를 HTML 파일로 저장한다

# 문서 4절("경보 기준 시간")에 확정 상태로 실험표, 그래프, 내 판단 한 문장을 넣는다
opinion = (                                            # 문서 4절에 들어갈 내 판단 한 문장
    f"체류 시간 기준을 {best_limit}초로 정하면 미탐 0건을 유지하면서 오탐을 {best_fp}건까지 줄일 수 있으며, "
    "남는 오탐(허가된 설비 점검)은 작업 허가 목록과 연계해 제외하도록 운영한다."
)
add_section(4, "확정", table=exp_df, fig=fig, opinion=opinion)  # daily_report의 add_section()으로 4절을 '확정' 상태로 반영한다
