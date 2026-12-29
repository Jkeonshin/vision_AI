"""
종합실습 5. 관제 시스템 구성도와 역할표 정리
① 단계표(단계·담당자·확인 항목)와 역할표(단계 + 역할)를 DataFrame으로
② 검사 1: 역할표에서 단계마다 주관(●)이 1명인가
③ 검사 2: 단계표의 담당자가 역할표에서 그 단계의 주관(●)인가
④ 검사 3: 확인 항목이 비었거나 "잘"이 들어간 표현인가
⑤ 검사마다 통과/확인 필요를 출력하고 문제 단계 이름 표시
⑥ stages.csv, roles.csv를 safety_note/day21에 저장하고 관리자 보고 두 줄 출력
⑦ 결과를 그려 safety_note/day21/c5_control_note.html로 저장하고, 문서 6절에 확정으로 넣기 (내 판단 한 문장)
"""
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 주어진 데이터
# ① 단계표(단계·담당자·확인 항목)를 딕셔너리 리스트에서 DataFrame으로 만든다
stages = pd.DataFrame([
    {"단계": "카메라 입력", "담당자": "관제 엔지니어", "확인 항목": "야간 화면에 사람 상자가 나오는가"},
    {"단계": "감지", "담당자": "관제 엔지니어", "확인 항목": "주 1회 놓친 장면 수"},
    {"단계": "판정", "담당자": "안전관리자", "확인 항목": "조건이 작업 표준과 같은가"},
    {"단계": "알림", "담당자": "관제 요원", "확인 항목": "10초 안에 도착했는가"},
    {"단계": "조치", "담당자": "관리감독자", "확인 항목": "알림이 잘 가는지"},
    {"단계": "보고", "담당자": "안전관리자", "확인 항목": "월간 조치 완료율"},
])

# ① 역할표(단계 + 역할 4개)를 리스트에서 DataFrame으로 만든다 (● 주관, ○ 협조, - 관여 안 함)
roles = pd.DataFrame([
    ["카메라 입력", "○", "●", "-", "-"],
    ["감지", "-", "●", "○", "-"],
    ["판정", "●", "○", "-", "○"],
    ["알림", "○", "○", "●", "○"],
    ["조치", "○", "-", "●", "○"],                  # 의도된 불일치: 관제 요원이 ●, 관리감독자가 ○
    ["보고", "●", "○", "-", "○"],
], columns=["단계", "안전관리자", "관제 엔지니어", "관제 요원", "관리감독자"])

FOLDER = os.path.join("safety_note", "day21")

# 여기에 코드를 작성하세요
role_cols = list(roles.columns[1:])                    # 첫 열("단계")을 제외한 역할 이름 4개를 리스트로 뽑는다


# ② 검사 1 함수: 역할표에서 단계마다 주관(●)이 정확히 1명인지 검사한다
def check_one_lead(role_df):                           # 역할표 DataFrame을 받아 주관 1명 규칙을 검사하는 함수
    bad = []                                           # 문제가 있는 단계 이름을 모아 둘 빈 리스트
    for i in range(len(role_df)):                      # 각 단계(행 번호 0~5)를 순서대로 확인한다
        cnt = 0                                        # 현재 단계의 ● 개수를 0부터 센다
        for col in role_cols:                          # 역할 4개 열을 하나씩 확인한다
            if role_df.loc[i, col] == "●":             # df.loc[i, col]로 칸 값이 "●"이면
                cnt += 1                               # 주관자 수 1 증가
        if cnt != 1:                                   # 주관자가 1명이 아니면
            bad.append(role_df.loc[i, "단계"])          # 해당 단계 이름을 문제 리스트에 추가한다
    return bad                                         # 문제 단계 이름 리스트 반환


# ③ 검사 2 함수: 단계표의 담당자가 역할표에서 그 단계의 주관(●)인지 검사한다
def check_owner_matches_lead(stage_df, role_df):       # 단계표와 역할표를 함께 받아 담당자=주관 일치 여부를 검사하는 함수
    bad = []                                           # 어긋난 단계 이름을 모아 둘 빈 리스트
    for i in range(len(stage_df)):                     # 두 표의 단계 순서가 같으므로 같은 행 번호 i로 비교한다
        owner = stage_df.loc[i, "담당자"]               # 단계표에서 i번째 단계의 담당자 이름을 꺼낸다
        if role_df.loc[i, owner] != "●":               # 역할표의 i번째 행, 담당자 열이 "●"이 아니면 불일치
            bad.append(stage_df.loc[i, "단계"])         # 불일치한 단계 이름을 문제 리스트에 추가한다
    return bad                                         # 문제 단계 이름 리스트 반환


# ④ 검사 3 함수: 확인 항목이 비었거나 "잘"처럼 모호한 표현이 들어갔는지 검사한다
def check_specific_metric(stage_df):                   # 단계표의 확인 항목이 구체적인지 검사하는 함수
    bad = []                                           # 모호하거나 비어 있는 단계 이름을 모아 둘 빈 리스트
    for i in range(len(stage_df)):                     # 각 단계의 확인 항목을 순서대로 확인한다
        text = str(stage_df.loc[i, "확인 항목"]).strip()  # 문자열로 바꾸고 앞뒤 공백을 제거한다
        if text == "" or "잘" in text:                 # 비어 있거나(" == ") 모호한 단어("잘" in text)가 들어 있으면
            bad.append(stage_df.loc[i, "단계"])         # 해당 단계 이름을 문제 리스트에 추가한다
    return bad                                         # 문제 단계 이름 리스트 반환


# ⑤ 세 가지 검사를 실행하고 검사마다 통과 / 확인 필요를 출력한다
checks = [                                             # (검사 이름, 문제 단계 리스트) 쌍을 리스트로 묶어 한 번에 처리한다
    ("주관 1명", check_one_lead(roles)),
    ("담당자 = 주관", check_owner_matches_lead(stages, roles)),
    ("확인 항목 구체적", check_specific_metric(stages)),
]

issues = []                                            # (검사 이름, 문제 단계) 쌍을 모두 모아 둘 리스트
bad_stages = set()                                     # 문제가 발견된 단계 이름(중복 제거)을 모아 둘 집합(set)

for name, bad_list in checks:                          # 세 검사 결과를 차례대로 꺼낸다
    if len(bad_list) == 0:                             # 문제 단계가 없으면 "통과" 출력
        print(f"{name}: 통과")
    else:                                              # 문제 단계가 있으면 "확인 필요"와 단계 리스트 출력
        print(f"{name}: 확인 필요 {bad_list}")
        for st in bad_list:                            # 문제 단계를 issues 리스트와 bad_stages 집합에 기록한다
            issues.append((name, st))
            bad_stages.add(st)

# ⑥ stages.csv, roles.csv를 safety_note/day21에 저장하고 관리자 보고 두 줄을 출력한다
os.makedirs(FOLDER, exist_ok=True)                     # os.makedirs()로 저장 폴더를 만든다 (이미 있어도 통과)
stages.to_csv(os.path.join(FOLDER, "stages.csv"), index=False, encoding="utf-8-sig")  # 단계표 CSV 저장
roles.to_csv(os.path.join(FOLDER, "roles.csv"), index=False, encoding="utf-8-sig")    # 역할표 CSV 저장
print("저장: stages.csv, roles.csv")                    # 저장 완료 출력

line1 = f"{len(stages)}개 단계 중 {len(bad_stages)}개 단계에서 문제가 나왔다: {issues}"  # 관리자 보고 첫째 줄
line2 = "조치 단계는 담당자를 관리감독자로 확정하고, 확인 항목을 '조치 완료까지 걸린 시간'처럼 셀 수 있게 고친다."  # 관리자 보고 둘째 줄
print("[관리자 보고]")
print(line1)
print(line2)

# ⑦ pd.merge()로 단계표와 역할표를 합쳐 go.Table로 그리고 HTML 저장 후 문서 6절에 확정으로 넣는다
merged = pd.merge(stages, roles, on="단계")             # pd.merge(..., on="단계")로 두 표를 "단계" 열 기준으로 하나로 합친다
merged["검사 결과"] = [                                 # 각 단계가 정상인지 확인 필요인지 한눈에 보이게 검사 결과 열을 추가한다
    "확인 필요" if st in bad_stages else "통과" for st in merged["단계"]
]

row_colors = [                                         # 문제 단계 행은 연한 빨강(#FFE5E5), 통과 행은 흰색(#FFFFFF)으로 강조한다
    "#FFE5E5" if st in bad_stages else "#FFFFFF" for st in merged["단계"]
]
cell_colors = [row_colors for _ in merged.columns]     # go.Table의 fill_color 형식(열 단위 리스트)에 맞춘다

fig = go.Figure(                                       # plotly의 go.Figure()로 표 도화지를 만든다
    go.Table(                                          # go.Table()로 합친 관제 노트 검사표를 그린다
        header=dict(                                   # header: 표 머리글 스타일
            values=list(merged.columns),               # 합친 표의 모든 열 이름 표시
            fill_color="#5D77FB",                      # 파란색 머리글 배경
            font=dict(color="white"),                  # 흰색 머리글 글자
        ),
        cells=dict(                                    # cells: 표 본문 스타일
            values=[merged[c] for c in merged.columns],  # 각 열의 값을 열 단위로 전달
            fill_color=cell_colors,                    # 문제 단계 행을 연한 빨간색으로 강조
            align="left",                              # 왼쪽 정렬
            height=30,                                 # 행 높이 30px
        ),
    )
)
fig.update_layout(                                     # update_layout()으로 표 제목과 크기를 설정한다
    title=f"관제 단계표·역할표 정합성 검사 결과 (문제 단계: {', '.join(sorted(bad_stages))})",
    width=1050,                                        # 표 너비
    height=380,                                        # 표 높이
)
fig.write_html(os.path.join(FOLDER, "c5_control_note.html"))  # write_html()로 HTML 파일 저장

# 문서 6절("운영 전에 고칠 것")에 확정 상태로 검사표와 내 판단 한 문장을 넣는다
opinion = f"{line1} — {line2}"                         # 관리자 보고 두 줄을 내 판단 문장으로 정리
add_section(6, "확정", fig=fig, opinion=opinion)        # daily_report의 add_section()으로 6절을 '확정' 상태로 반영한다
