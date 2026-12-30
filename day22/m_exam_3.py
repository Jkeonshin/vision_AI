# 종합 실습 ③. 11월 경보·조치 점검 보고서
# 목표: 경영책임자 반기 점검 보고에 들어갈 오탐 비율, 실제 위험 조치 완료율,
#       24시간 초과·미조치 경보 및 구역별 현황을 집계해 CSV/HTML로 저장하고 문서 3절을 "확정"한다.
# 할 일:
# ① 판정별 건수 출력
# ② 오탐 비율 = 오탐 / (실제 위험 + 오탐) * 100 (판단 보류·미확인은 따로 출력, 분모가 0이면 "산출 불가")
# ③ 실제 위험 조치 완료율 = 조치 완료 / 실제 위험 * 100
# ④ 조치가 24시간을 넘긴 경보와 미조치 경보의 ID 출력
# ⑤ 구역별 실제 위험 수와 미조치 수를 표로 출력
# ⑥ 구역 × 판정 건수를 safety_note/day22/alert_audit.csv로 저장
# ⑦ 관리자 보고 세 줄 출력 (비율 두 개, 고칠 곳)
# ⑧ 결과를 그려 safety_note/day22/c3_alert_audit.html로 저장하고, 문서 3절에 확정으로 넣기 (내 판단 한 문장)

"""출력 예
판정별: {'실제 위험': 15, '오탐': 6, '판단 보류': 2, '미확인': 1}
오탐 비율: 28.6% / 판단 보류·미확인 3 건은 따로
조치 완료율: 80.0% (12/15)
24시간 초과: ['A-1110', 'A-1117'] / 미조치: ['A-1108', 'A-1115', 'A-1124']
       구역  실제 위험  미조치
   A동 프레스      4    1
  B동 적재구역      2    0
C동 지게차 통로      6    2
   D동 출하장      3    0
[관리자 보고]
11월 경보 24건, 오탐 비율 28.6%, 실제 위험 조치 완료율 80.0%.
미조치가 가장 많은 구역은 C동 지게차 통로 - 조치 담당과 연락 경로를 점검한다.
미조치·지연 기록은 그대로 남으므로 이번 달 안에 조치하고 결과를 기록한다.
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data와 safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(m_exam_3.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
df = pd.read_csv("data/alerts_nov.csv", encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])
FOLDER = os.path.join("safety_note", "day22")          # 산출물을 저장할 폴더 경로

# 1. ① 판정별 건수 출력
verdict_counts = {k: int(v) for k, v in df["판정"].value_counts().items()}  # value_counts()로 판정별 건수 집계
print("판정별:", verdict_counts)                       # 판정별 건수 딕셔너리 출력

# 2. ② 오탐 비율 = 오탐 / (실제 위험 + 오탐) * 100 (판단 보류·미확인은 분모에서 제외하고 따로 출력)
real_cnt = verdict_counts.get("실제 위험", 0)           # 실제 위험 건수
false_cnt = verdict_counts.get("오탐", 0)               # 오탐 건수
other_cnt = verdict_counts.get("판단 보류", 0) + verdict_counts.get("미확인", 0)  # 판단 보류 + 미확인 건수
denom = real_cnt + false_cnt                           # 오탐 비율 분모 (실제 위험 + 오탐)
false_rate = f"{false_cnt / denom * 100:.1f}%" if denom > 0 else "산출 불가"  # 분모가 0이면 "산출 불가"
print(f"오탐 비율: {false_rate} / 판단 보류·미확인 {other_cnt} 건은 따로")

# 3. ③ 실제 위험 조치 완료율 = 조치 완료 / 실제 위험 * 100
real = df[df["판정"] == "실제 위험"].copy()            # 실제 위험 경보만 따로 골라낸다
done_cnt = int(real["조치완료시각"].notna().sum())     # 조치완료시각이 비어 있지 않은 완료 건수
done_rate = f"{done_cnt / len(real) * 100:.1f}%" if len(real) > 0 else "산출 불가"
print(f"조치 완료율: {done_rate} ({done_cnt}/{len(real)})")

# 4. ④ 조치가 24시간을 넘긴 경보와 미조치 경보의 ID 출력
real["걸린시간"] = (real["조치완료시각"] - real["발생시각"]).dt.total_seconds() / 3600  # 조치 소요 시간(시간 단위)
over_ids = list(real[real["걸린시간"] > 24]["경보ID"]) # 24시간 초과 경보 ID 목록
open_ids = list(real[real["조치완료시각"].isna()]["경보ID"])  # 조치완료시각이 빈 칸(NaT)인 미조치 경보 ID 목록
print(f"24시간 초과: {over_ids} / 미조치: {open_ids}")

# 5. ⑤ 구역별 실제 위험 수와 미조치 수를 표로 출력
zones = sorted(df["구역"].unique())                    # 전체 구역 이름을 가나다순으로 정렬
real_by_zone = real.groupby("구역").size()             # 구역별 실제 위험 건수
open_by_zone = real[real["조치완료시각"].isna()].groupby("구역").size()  # 구역별 미조치 건수

zone_summary = pd.DataFrame({                          # 구역별 실제 위험·미조치 요약 표 생성
    "구역": zones,
    "실제 위험": [int(real_by_zone.get(z, 0)) for z in zones],
    "미조치": [int(open_by_zone.get(z, 0)) for z in zones],
})
print(zone_summary.to_string(index=False))             # 인덱스 없이 표 출력

# 6. ⑥ 구역 × 판정 건수를 safety_note/day22/alert_audit.csv로 저장
zone_verdict = df.groupby(["구역", "판정"]).size().reset_index(name="건수")  # 구역·판정 조합별 건수 집계
os.makedirs(FOLDER, exist_ok=True)                     # safety_note/day22 폴더가 없으면 생성한다
zone_verdict.to_csv(os.path.join(FOLDER, "alert_audit.csv"), index=False, encoding="utf-8-sig")  # CSV 저장

# 7. ⑦ 관리자 보고 세 줄 출력 (비율 두 개, 고칠 곳)
worst_zone = zone_summary.loc[zone_summary["미조치"].idxmax(), "구역"]  # 미조치 건수가 가장 많은 구역 찾기
print("[관리자 보고]")
print(f"11월 경보 {len(df)}건, 오탐 비율 {false_rate}, 실제 위험 조치 완료율 {done_rate}.")
print(f"미조치가 가장 많은 구역은 {worst_zone} - 조치 담당과 연락 경로를 점검한다.")
print("미조치·지연 기록은 그대로 남으므로 이번 달 안에 조치하고 결과를 기록한다.")

# 8. ⑧ 결과를 px.bar(color=, barmode="group")로 그려 저장하고 문서 3절에 확정으로 넣기
fig = px.bar(                                          # 구역별·판정별 경보 건수를 묶음 막대그래프로 그린다
    zone_verdict,
    x="구역",                                          # X축: 구역
    y="건수",                                          # Y축: 경보 건수
    color="판정",                                      # 판정별 색상 구분
    barmode="group",                                   # 판정별 막대를 나란히 배치
    text="건수",                                       # 막대 위에 건수 표시
    category_orders={"판정": ["실제 위험", "오탐", "판단 보류", "미확인"]},  # 판정 표시 순서 통일
    color_discrete_map={                               # 판정별 직관적인 색상 지정
        "실제 위험": "#E05A47",                        # 빨강
        "오탐": "#5D77FB",                             # 파랑
        "판단 보류": "#E08600",                        # 주황
        "미확인": "#868E96",                           # 회색
    },
    title=f"11월 구역별·판정별 경보 현황 (오탐 비율 {false_rate} · 조치 완료율 {done_rate})",
)
fig.update_traces(textposition="outside")              # 건수 숫자를 막대 바깥쪽 위에 표시한다
fig.update_layout(width=950, height=450)               # 그래프 크기 설정

fig.write_html(os.path.join(FOLDER, "c3_alert_audit.html"))  # safety_note/day22/c3_alert_audit.html로 저장

opinion = (                                            # 문서 3절 확정 판단 한 문장
    f"오탐 비율은 {false_rate}, 실제 위험 조치 완료율은 {done_rate}이며 "
    f"미조치가 가장 많은 {worst_zone}의 담당·연락 경로를 점검해 미조치 {len(open_ids)}건을 이번 달 안에 완료한다."
)
add_section(3, "확정", table=zone_summary, fig=fig, opinion=opinion)  # 문서 3절을 "확정"으로 반영한다
