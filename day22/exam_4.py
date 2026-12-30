# 실습. 영상 열람 요청 처리 기한 점검
# 목표. 정보주체의 영상 열람 요청을 10일 안에 처리했는지 확인하고, 기한이 지난 미처리 요청을 찾는다
# 문제
# 왜 하나 열람 요청은 10일을 넘기면 그 자체로 위반이 될 수 있다. 바쁠 때 놓치는 요청을 날짜로 걸러 낸다
# 사용할 것 pd.read_csv(parse_dates=), pd.Timestamp, pd.Timedelta(days=), isna(), for문, if / elif, value_counts, px.bar, add_section
# ① 요청마다 처리 기한 = 요청일 + 10일을 새 열로 계산
# ② 처리일이 있으면 기한 안인지 비교해 "기한 내 처리" / "기한 넘겨 처리"
# ③ 처리일이 비었으면 기준일과 기한을 비교해 "미처리·기한 남음" / "미처리·기한 지남"
# ④ 요청ID, 기한, 상태를 출력하고 상태별 건수 출력
# ⑤ "미처리·기한 지남" 요청을 오늘 처리할 목록으로 출력
# ⑥ 결과를 그려 out/p4_view_deadline.html로 저장하고, 문서 4절에 초안으로 넣기 (내 판단 한 문장)
# 확인: 기한 내 처리 3건, 기한 넘겨 처리 1건(R-02), 미처리·기한 지남 1건(R-04), 미처리·기한 남음 1건(R-05)

"""출력 예
요청ID      요청자         기한        상태
R-01  작업자 김OO 2026-11-30   기한 내 처리
R-02  작업자 이OO 2026-12-04  기한 넘겨 처리
R-03  작업자 박OO 2026-12-11   기한 내 처리
R-04 협력업체 최OO 2026-12-15 미처리·기한 지남
R-05  작업자 정OO 2026-12-25 미처리·기한 남음
R-06  작업자 한OO 2026-12-28   기한 내 처리
{'기한 내 처리': 3, '기한 넘겨 처리': 1, '미처리·기한 지남': 1, '미처리·기한 남음': 1}
오늘 처리할 요청: ['R-04']
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data, out, safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(exam_4.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
df = pd.read_csv("data/view_requests.csv", encoding="utf-8-sig", parse_dates=["요청일", "처리일"])
TODAY = pd.Timestamp("2026-12-21")                     # 기준일
DAYS = 10                                              # 열람 처리 기한 (일)

# 여기에 코드를 작성하세요

# 1. ① 요청마다 처리 기한 = 요청일 + 10일을 새 열로 계산
df["기한"] = df["요청일"] + pd.Timedelta(days=DAYS)     # 요청일에 10일(DAYS)을 더해 처리 기한 열을 만든다

# 2. ②·③ 처리일 유무와 기한·기준일 비교로 각 요청의 상태 판정 (for문, isna(), if / elif)
statuses = []                                          # 요청별 상태를 담을 빈 리스트
for i in range(len(df)):                               # 전체 행을 순서대로 확인한다
    row = df.loc[i]                                    # i번째 요청 행을 꺼낸다
    if pd.isna(row["처리일"]):                         # ③ 처리일이 비어 있으면(미처리)
        if TODAY > row["기한"]:                        # 기준일이 기한을 넘겼으면
            statuses.append("미처리·기한 지남")         # 기한이 지난 미처리 요청으로 판정한다
        else:                                          # 아직 기한이 남았으면
            statuses.append("미처리·기한 남음")         # 기한이 남은 미처리 요청으로 판정한다
    elif row["처리일"] <= row["기한"]:                  # ② 처리일이 있고 기한 안에 처리했으면
        statuses.append("기한 내 처리")                 # 기한 내 처리로 판정한다
    else:                                              # 처리일이 기한을 넘겼으면
        statuses.append("기한 넘겨 처리")               # 기한 넘겨 처리로 판정한다

df["상태"] = statuses                                  # 판정 결과 리스트를 "상태" 열로 추가한다

# 3. ④ 요청ID, 요청자, 기한, 상태를 출력하고 상태별 건수 출력
print(df[["요청ID", "요청자", "기한", "상태"]].to_string(index=False))  # 출력 예 형식에 맞춰 표 출력

status_counts = {k: int(v) for k, v in df["상태"].value_counts().items()}  # value_counts()로 상태별 건수를 세어 딕셔너리로 만든다
print(status_counts)                                   # 상태별 건수 출력

# 4. ⑤ "미처리·기한 지남" 요청을 오늘 처리할 목록으로 출력
urgent = list(df[df["상태"] == "미처리·기한 지남"]["요청ID"])  # 기한이 지난 미처리 요청 ID만 뽑는다
print("오늘 처리할 요청:", urgent)                      # 오늘 처리할 요청 목록 출력

# 5. ⑥ 결과를 px.bar로 그려 out/p4_view_deadline.html로 저장하고 문서 4절에 초안으로 넣기
order = ["기한 내 처리", "기한 넘겨 처리", "미처리·기한 지남", "미처리·기한 남음"]  # 막대 표시 순서 지정
chart_df = pd.DataFrame({                              # 상태별 건수 막대그래프용 DataFrame 생성
    "상태": order,
    "건수": [status_counts.get(s, 0) for s in order],
})

fig = px.bar(                                          # 상태별 영상 열람 요청 건수를 막대그래프로 그린다
    chart_df,
    x="상태",                                          # X축: 처리 상태
    y="건수",                                          # Y축: 요청 건수
    color="상태",                                      # 상태별로 막대 색상을 다르게 지정
    text="건수",                                       # 막대 위에 건수 표시
    color_discrete_map={                               # 상태별 직관적인 색상 매핑
        "기한 내 처리": "#2B7A3D",                     # 초록
        "기한 넘겨 처리": "#E08600",                   # 주황
        "미처리·기한 지남": "#E05A47",                 # 빨강 (즉시 조치 필요)
        "미처리·기한 남음": "#5D77FB",                 # 파랑
    },
    title=f"영상 열람 요청 처리 기한 점검 (기준일 {TODAY.strftime('%Y-%m-%d')} · 오늘 처리 필요 {len(urgent)}건)",
)
fig.update_traces(textposition="outside")              # 건수 숫자를 막대 바깥쪽 위에 표시한다
fig.update_layout(width=900, height=430, showlegend=False)  # 그래프 크기 설정 및 중복 범례 숨김

os.makedirs("out", exist_ok=True)                      # out 폴더가 없으면 생성한다
fig.write_html("out/p4_view_deadline.html")            # 완성된 그래프를 out/p4_view_deadline.html로 저장한다

opinion = (                                            # 문서 4절에 넣을 내 판단 한 문장
    f"기한이 지난 미처리 요청 {urgent}은 오늘 즉시 처리하고, "
    f"기한이 남은 R-05(2026-12-25 마감)도 10일 기한을 넘기지 않도록 사전 알림 체계를 운영해야 한다."
)
add_section(4, "초안", fig=fig, opinion=opinion)       # daily_report의 add_section()으로 문서 4절에 초안으로 넣는다
