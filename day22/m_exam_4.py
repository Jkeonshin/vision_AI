# 종합 실습 ④. 영상 요청 검토 규칙과 제공 기록 대장
# 목표: 영상 요청마다 정해진 우선순위 규칙(거절 -> 본인 -> 법적 근거 -> 동의·비식별 -> 보류)을 적용해
#       일관되게 판정하고, 제공 기록 대장(CSV)과 검토표(HTML)를 저장해 문서 4절을 "확정"한다.
# 할 일:
# ① 검토 규칙을 위에서부터 차례로 적용하는 함수를 만든다
#    1) 목적에 '근태'·'징계'가 있으면 거절  2) 본인 영상이면 허용  3) 법적 근거가 있으면 허용
#    4) 동의 또는 비식별이면 조건부         5) 나머지는 보류
# ② 요청마다 판정과 조건을 출력
# ③ 본인 열람(본인 영상 Y)은 처리 기한(요청일 + 10일)을 함께 출력
# ④ 판정별 건수 출력
# ⑤ 허용·조건부 건만 골라 요청ID·요청자·목적·조건을 제공 기록 대장으로 safety_note/day22/video_log.csv에 저장
# ⑥ 보류 건은 '개인정보 보호책임자 검토 필요' 목록으로 출력
# ⑦ 결과를 그려 safety_note/day22/c4_video_review.html로 저장하고, 문서 4절에 확정으로 넣기 (내 판단 한 문장)

"""출력 예
V-01 작업자 본인: 허용 - 본인 열람, 다른 사람은 가림 / 기한 2026-12-12
V-02 경찰: 허용 - 근거 문서 확인, 필요한 시간·카메라만
V-03 생산팀장: 거절 - 설치 목적(안전) 밖 이용
V-04 근로감독관: 허용 - 근거 문서 확인, 필요한 시간·카메라만
V-05 교육팀: 조건부 - 동의 범위 또는 가린 영상만
V-06 보험사: 조건부 - 동의 범위 또는 가린 영상만
V-07 협력업체 안전관리자: 보류 - 개인정보 보호책임자 검토
V-08 관제 엔지니어: 조건부 - 동의 범위 또는 가린 영상만
판정별: {'허용': 3, '조건부': 3, '거절': 1, '보류': 1}
제공 기록 대장: 6 건 저장
개인정보 보호책임자 검토 필요: ['V-07']
"""
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data와 safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(m_exam_4.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig", parse_dates=["요청일"])
FOLDER = os.path.join("safety_note", "day22")          # 산출물을 저장할 폴더 경로

# 1. ① 검토 규칙을 위에서부터 차례로 적용하는 함수 정의
def decide(r):                                         # 요청 한 행(r)을 받아 (판정, 조건) 튜플 반환
    if "근태" in r["목적"] or "징계" in r["목적"]:      # 1) 목적에 '근태' 또는 '징계'가 있으면 가장 먼저 거절
        return "거절", "설치 목적(안전) 밖 이용"
    if r["본인 영상"] == "Y":                          # 2) 찍힌 본인의 열람 요청이면 허용
        return "허용", "본인 열람, 다른 사람은 가림"
    if r["법적 근거"] == "Y":                          # 3) 영장·조사 권한 등 법적 근거가 있으면 허용
        return "허용", "근거 문서 확인, 필요한 시간·카메라만"
    if r["동의"] == "Y" or r["비식별"] == "Y":         # 4) 동의가 있거나 비식별 처리하면 조건부 허용
        return "조건부", "동의 범위 또는 가린 영상만"
    return "보류", "개인정보 보호책임자 검토"          # 5) 위 어디에도 해당하지 않으면 보호책임자 검토로 보류


# 2. ②·③ 요청마다 판정·조건을 계산해 출력 (본인 영상 Y이면 요청일 + 10일 기한도 함께 출력)
verdicts = []                                          # 판정 결과를 모을 리스트
conditions = []                                        # 조건 문구를 모을 리스트

for i in range(len(reqs)):                             # 요청 행을 처음부터 끝까지 순회한다
    row = reqs.loc[i]                                  # i번째 요청 행 꺼내기
    verdict, cond = decide(row)                        # 검토 규칙 함수로 판정과 조건 계산
    verdicts.append(verdict)
    conditions.append(cond)

    line = f"{row['요청ID']} {row['요청자']}: {verdict} - {cond}"  # 기본 출력 문장
    if row["본인 영상"] == "Y":                        # 본인 열람 요청이면 처리 기한(요청일 + 10일) 추가
        deadline = (row["요청일"] + pd.Timedelta(days=10)).strftime("%Y-%m-%d")
        line += f" / 기한 {deadline}"
    print(line)                                        # 요청별 검토 결과 한 줄 출력

reqs["판정"] = verdicts                                # 판정 열 추가
reqs["조건"] = conditions                              # 조건 열 추가

# 3. ④ 판정별 건수 출력
verdict_counts = {k: int(v) for k, v in reqs["판정"].value_counts().items()}  # 판정별 건수 집계
print("판정별:", verdict_counts)                       # 판정별 건수 딕셔너리 출력

# 4. ⑤ 허용·조건부 건만 골라 제공 기록 대장(safety_note/day22/video_log.csv)으로 저장
video_log = reqs[reqs["판정"].isin(["허용", "조건부"])][["요청ID", "요청자", "목적", "조건"]]  # 제공 대상 6건 추출
os.makedirs(FOLDER, exist_ok=True)                     # safety_note/day22 폴더가 없으면 생성한다
video_log.to_csv(os.path.join(FOLDER, "video_log.csv"), index=False, encoding="utf-8-sig")  # 대장 CSV 저장
print("제공 기록 대장:", len(video_log), "건 저장")    # 저장된 건수 출력

# 5. ⑥ 보류 건은 '개인정보 보호책임자 검토 필요' 목록으로 출력
hold_ids = list(reqs[reqs["판정"] == "보류"]["요청ID"])  # 보류 판정 요청 ID 목록 추출
print("개인정보 보호책임자 검토 필요:", hold_ids)      # 보류 목록 출력

# 6. ⑦ 결과를 Plotly 표(go.Table)로 그려 safety_note/day22/c4_video_review.html로 저장하고 문서 4절 확정
color = {                                              # 판정별 행 배경색 매핑 (예시 이미지와 동일)
    "허용": "#E7F5EC",                                 # 연초록
    "조건부": "#FFF4E5",                               # 연주황
    "보류": "#F1F3F5",                                 # 연회색
    "거절": "#FFD6D6",                                 # 연빨강
}
cols = ["요청ID", "요청자", "목적", "판정", "조건"]    # 표에 표시할 5개 열

fig = go.Figure(                                       # Plotly 표 도화지 생성
    go.Table(
        columnwidth=[75, 160, 180, 75, 250],           # 각 열의 상대 너비 설정
        header=dict(                                   # 표 머리글 스타일 설정
            values=cols,                               # 5개 열 이름을 머리글에 넣는다
            fill_color="#33395C",                      # 진한 남색 배경
            font=dict(color="white", size=13),         # 흰색 글자
            align="center",                            # 머리글 가운데 정렬
            height=34,                                 # 머리글 높이
        ),
        cells=dict(                                    # 표 본문 셀 스타일 설정
            values=[reqs[c] for c in cols],            # 각 열의 데이터를 열 단위로 전달
            align="left",                              # 셀 내용 왼쪽 정렬
            height=32,                                 # 행 높이 32px
            font=dict(color="#222222", size=12),       # 본문 글자색 및 크기
            fill_color=[[color[j] for j in reqs["판정"]]] * len(cols),  # 판정별 행 배경색 적용
        ),
    )
)
fig.update_layout(                                     # 표 제목과 전체 크기 설정
    title="영상 요청 검토 결과 - 허용·조건부는 제공 기록 대장에 남긴다",
    width=1050,                                        # 가로 너비
    height=420,                                        # 세로 높이
)

fig.write_html(os.path.join(FOLDER, "c4_video_review.html"))  # safety_note/day22/c4_video_review.html로 저장

opinion = (                                            # 문서 4절 확정 판단 한 문장
    f"전체 {len(reqs)}건 중 허용·조건부 {len(video_log)}건은 제공 기록 대장에 남겨 관리하고, "
    f"근태 목적 요청(V-03)은 거절하며 보류 건({', '.join(hold_ids)})은 개인정보 보호책임자 검토 후 처리한다."
)
add_section(4, "확정", fig=fig, opinion=opinion)       # 문서 4절을 "확정"으로 반영한다
