"""
종합실습 2. 역할표 고치고 업무량 보기
① check(df) 함수: 단계마다 ● 개수를 세어 1이 아닌 단계 리스트 반환
② 고치기 전 검사 결과 출력
③ 규칙대로 고치기: 알림 주관은 관제 요원만 (관제 엔지니어는 ○), 보고 주관은 안전관리자
④ 고친 뒤 다시 검사해 문제 없음을 확인
⑤ 역할별 주관·협조 수 출력, 협조가 가장 많은 역할(같으면 모두)을 관리자 보고로 출력
⑥ safety_note/day21/role_table_fixed.csv로 저장
⑦ 결과를 그려 safety_note/day21/c2_role_fix.html로 저장하고, 문서 3절에 확정으로 넣기 (내 판단 한 문장)
"""
import os
import pandas as pd
import plotly.express as px
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")
roles = list(df.columns[1:])
FOLDER = os.path.join("safety_note", "day21")

# 여기에 코드를 작성하세요
# ① check(df) 함수: 단계마다 ●(주관) 개수를 세어 1이 아닌 문제 단계 리스트를 반환한다
def check(table):                                      # 역할표 데이터프레임을 받아 검사하는 함수 정의
    bad = []                                           # 주관자 수가 1명이 아닌 단계 이름을 담을 빈 리스트
    for i in range(len(table)):                        # 바깥 for문: 각 행(단계) 번호를 순서대로 꺼낸다
        count = 0                                      # 현재 단계의 ●(주관) 개수를 0부터 센다
        for role in roles:                             # 안쪽 for문: 역할 열 이름 4개를 하나씩 꺼낸다
            if table.loc[i, role] == "●":              # df.loc[행, 열]로 칸 값을 확인해 "●"이면
                count += 1                             # 주관자 수를 1 늘린다
        if count != 1:                                 # 주관자 수가 1명이 아니면(0명 또는 2명 이상)
            bad.append(table.loc[i, "단계"])            # 해당 단계 이름을 bad 리스트에 추가한다
    return bad                                         # 문제 단계 이름 리스트를 반환한다


# ② 고치기 전 검사 결과를 출력한다
before = check(df)                                     # 고치기 전 역할표를 check() 함수로 검사한다
print("고치기 전:", before)                             # 문제 단계 리스트(['알림', '보고'])를 출력한다

# ③ 규칙대로 고치기: 알림 주관은 관제 요원만(관제 엔지니어는 ○), 보고 주관은 안전관리자(●)
alert_idx = df[df["단계"] == "알림"].index[0]           # "단계"가 "알림"인 행의 번호(인덱스)를 찾는다
df.loc[alert_idx, "관제 엔지니어"] = "○"                # 알림 단계의 관제 엔지니어를 ●에서 ○(협조)로 바꾼다

report_idx = df[df["단계"] == "보고"].index[0]          # "단계"가 "보고"인 행의 번호(인덱스)를 찾는다
df.loc[report_idx, "안전관리자"] = "●"                  # 보고 단계의 안전관리자를 ○에서 ●(주관)로 바꾼다

# ④ 고친 뒤 다시 검사해 문제가 없음을 확인한다
after = check(df)                                      # 고친 역할표를 check() 함수로 다시 검사한다
print("고친 뒤:", "문제 없음" if len(after) == 0 else after)  # 문제 리스트가 비어 있으면 "문제 없음" 출력

# ⑤ 역할별 주관(●)·협조(○) 수를 세어 출력하고, 협조가 가장 많은 역할을 관리자 보고로 출력한다
assist_counts = {}                                     # 역할별 협조(○) 개수를 담아 둘 빈 딕셔너리
rows = []                                              # 막대 그래프를 그릴 데이터(역할, 표시, 개수)를 모을 빈 리스트

for role in roles:                                     # 바깥 for문: 역할 4개를 순서대로 꺼낸다
    lead = 0                                           # 현재 역할의 주관(●) 개수 초기화
    assist = 0                                         # 현재 역할의 협조(○) 개수 초기화
    for i in range(len(df)):                           # 안쪽 for문: 6개 단계를 모두 확인한다
        mark = df.loc[i, role]                         # i번째 단계에서 현재 역할의 표시(●, ○, -)를 꺼낸다
        if mark == "●":                                # 표시가 ●이면 주관 개수 1 증가
            lead += 1
        elif mark == "○":                              # 표시가 ○이면 협조 개수 1 증가
            assist += 1
    assist_counts[role] = assist                       # 딕셔너리에 {역할: 협조 수} 형태로 저장한다
    print(f"{role}: 주관 {lead} 협조 {assist}")         # 역할별 주관·협조 수를 출력한다

    rows.append({"역할": role, "표시": "주관 ●", "개수": lead})    # 그래프용 데이터에 주관 행 추가
    rows.append({"역할": role, "표시": "협조 ○", "개수": assist})  # 그래프용 데이터에 협조 행 추가

max_assist = max(assist_counts.values())               # max()로 역할별 협조 수 중 가장 큰 값(3)을 찾는다
top_roles = [r for r, c in assist_counts.items() if c == max_assist]  # 협조 수가 최대값과 같은 역할을 모두 리스트로 모은다
print(f"[관리자 보고] 협조가 가장 많은 역할은 {top_roles}({max_assist}개 단계)라 주간 관제 회의에 항상 참석한다")  # 관리자 보고 출력

# ⑥ 고친 역할표를 safety_note/day21/role_table_fixed.csv로 저장한다
os.makedirs(FOLDER, exist_ok=True)                     # os.makedirs()로 safety_note/day21 폴더를 만든다 (이미 있어도 통과)
df.to_csv(os.path.join(FOLDER, "role_table_fixed.csv"), index=False, encoding="utf-8-sig")  # 한글 깨짐 없이 CSV 저장

# ⑦ 결과를 그룹 막대 그래프로 그려 safety_note/day21/c2_role_fix.html로 저장하고, 문서 3절에 확정으로 넣는다
chart_df = pd.DataFrame(rows)                          # 모아 둔 rows 리스트를 그래프용 데이터프레임으로 바꾼다
fig = px.bar(                                          # plotly.express의 px.bar()로 역할별 업무량 막대 그래프를 만든다
    chart_df,                                          # 그래프 데이터프레임
    x="역할",                                          # x축: 역할 4개
    y="개수",                                          # y축: 주관·협조 개수
    color="표시",                                       # color: "주관 ●"과 "협조 ○"을 색으로 구분
    barmode="group",                                   # barmode="group": 주관과 협조 막대를 나란히 배치
    text_auto=True,                                    # text_auto=True: 막대 안/위에 숫자 자동 표시
    color_discrete_map={"주관 ●": "#5D77FB", "협조 ○": "#BDC8FF"},  # 예시 이미지와 동일한 파랑/연파랑 색상 지정
    title="고친 역할표의 역할별 업무량",                  # 예시 이미지와 동일한 그래프 제목
)
fig.write_html(os.path.join(FOLDER, "c2_role_fix.html"))  # write_html()로 그래프를 HTML 파일로 저장한다

# 문서 3절("단계별 역할 분담")에 확정 상태로 고친 표, 그래프, 내 판단 한 문장을 넣는다
opinion = (                                            # 문서 3절에 들어갈 내 판단 한 문장
    f"알림은 관제 요원, 보고는 안전관리자로 단독 주관자를 확정해 전 단계의 책임 공백을 없앴으며, "
    f"협조가 가장 많은 {top_roles}({max_assist}개 단계)은 주간 관제 회의에 필수 참석하도록 운영한다."
)
add_section(3, "확정", table=df, fig=fig, opinion=opinion)  # daily_report의 add_section()으로 3절을 '확정' 상태로 반영한다
