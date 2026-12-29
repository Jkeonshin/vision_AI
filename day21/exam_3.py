"""
실습. 역할표 검사
① data/role_table.csv를 읽고 첫 열을 뺀 나머지 열 이름을 역할 목록으로
② 단계마다 ● 개수를 세어 "주관 수" 열 추가
③ 주관 수가 1이 아닌 단계 이름을 리스트로 모아 출력
④ 문제 단계마다 관리자 보고 한 줄 출력
⑤ 결과를 그려 out/p3_role_check.html로 저장하고, 문서 3절에 초안으로 넣기 (내 판단 한 문장)
확인: 알림은 주관 2명, 보고는 0명 - 두 단계가 확인 필요
"""
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")              # ● 주관  ○ 협조  - 관여 안 함

# 여기에 코드를 작성하세요
# ① 첫 열("단계")을 뺀 나머지 열 이름을 역할 목록으로 만든다
roles = list(df.columns[1:])                        # df.columns[1:]로 인덱스 1번부터 끝까지(안전관리자~관리감독자) 열 이름을 슬라이싱한다

# ② 이중 for문으로 단계마다 ●(주관) 개수를 세어 "주관 수" 열을 추가한다
counts = []                                         # 각 단계의 주관자 수(● 개수)를 차례대로 담을 빈 리스트
for i in range(len(df)):                            # 바깥 for문: 표의 각 행 번호(0~5, 단계별)를 순서대로 꺼낸다
    count = 0                                       # 현재 단계의 ● 개수를 0부터 세기 시작한다
    for role in roles:                              # 안쪽 for문: 역할 목록(열 이름)을 하나씩 꺼낸다
        if df.loc[i, role] == "●":                  # df.loc[i, role]로 i번째 행, role 열의 칸 값을 확인해 "●"이면
            count += 1                              # 주관자 수를 1 늘린다
    counts.append(count)                            # append()로 현재 단계의 주관자 수를 counts 리스트에 추가한다

df["주관 수"] = counts                               # 계산한 주관자 수 리스트를 df의 새 열("주관 수")로 붙인다
print(df[["단계", "주관 수"]])                       # "단계"와 "주관 수" 두 열만 뽑아 표 형태로 출력한다

# ③ 주관 수가 1이 아닌 단계 이름을 리스트로 모아 출력한다
bad_rows = df[df["주관 수"] != 1]                    # 조건(df["주관 수"] != 1)으로 주관자가 1명이 아닌 문제 행만 골라낸다
need_check = list(bad_rows["단계"])                  # 골라낸 행에서 "단계" 열 값만 꺼내 파이썬 리스트로 만든다
print("확인 필요:", need_check)                      # 확인이 필요한 단계 이름 목록을 출력한다

# ④ 문제 단계마다 관리자 보고 한 줄을 출력한다
for stage in need_check:                            # 문제 단계 이름을 하나씩 꺼내 반복한다
    print(f"[관리자 보고] '{stage}' 단계는 주관자가 1명이 아니므로 책임자를 다시 정해야 한다.")  # f-string으로 보고 문장을 출력한다

# ⑤ 결과를 표(go.Table)로 그려 out/p3_role_check.html로 저장하고, 문서 3절에 초안으로 넣는다
row_colors = [                                      # 문제 행(주관 수 != 1)은 연한 빨강, 정상 행은 흰색으로 행 배경색 리스트를 만든다
    "#FFE5E5" if c != 1 else "#FFFFFF" for c in df["주관 수"]
]
cell_colors = [row_colors for _ in df.columns]      # go.Table의 fill_color는 열 단위로 받으므로 열 개수만큼 행 색상 리스트를 반복해 맞춘다

fig = go.Figure(                                    # plotly의 go.Figure()로 표 도화지를 만든다
    go.Table(                                       # go.Table()로 역할표 검사 결과를 표로 그린다
        header=dict(                                # header: 표 맨 위 열 이름 줄 스타일 설정
            values=list(df.columns),                # 모든 열 이름(단계, 역할 4개, 주관 수)을 머리글로 넣는다
            fill_color="#5D77FB",                   # 머리글 배경색을 파란색 계열로 지정한다
            font=dict(color="white"),               # 머리글 글자색을 흰색으로 지정한다
        ),
        cells=dict(                                 # cells: 표 본문 칸 내용과 색상 스타일 설정
            values=[df[c] for c in df.columns],     # 각 열의 데이터를 열 단위로 꺼내 넣는다
            fill_color=cell_colors,                 # fill_color로 주관 수가 1이 아닌 문제 행을 연한 빨간색으로 강조한다
            align="center",                         # 기호(●, ○, -)와 숫자가 보기 좋게 가운데 정렬한다
            height=30,                              # 각 행의 높이를 30px로 맞춘다
        ),
    )
)
fig.update_layout(                                  # update_layout()으로 표 제목과 크기를 지정한다
    title=f"관제 단계별 역할표 검사 결과 (확인 필요: {', '.join(need_check)})",  # join()으로 문제 단계들을 쉼표로 이어 제목에 표시한다
    width=900,                                      # 표 너비 설정
    height=380,                                     # 표 높이 설정
)

os.makedirs("out", exist_ok=True)                   # os.makedirs()로 out 폴더를 만든다 (이미 있어도 오류 없이 통과)
fig.write_html("out/p3_role_check.html")            # write_html()로 결과 표를 HTML 파일로 저장한다

# 문서 3절("단계별 역할 분담")에 초안으로 표와 내 판단 한 문장을 넣는다
opinion = (                                         # 문서 3절에 들어갈 내 판단 한 문장을 작성한다
    f"역할표 검사 결과 {', '.join(need_check)} 단계의 주관자가 1명이 아니므로, "
    "알림은 관제 요원 1명·보고는 안전관리자 1명으로 단독 주관자를 확정해 책임 공백과 떠넘김을 막아야 한다."
)
add_section(3, "초안", fig=fig, opinion=opinion)     # daily_report의 add_section()으로 3절을 '초안' 상태로 보고서 HTML에 반영한다



# ------------------------------------------------------------------------------------------------------------

# 바이브 코딩용 작성 

# 조건 1 .pd.read_csv, df.columns[1:], 이중 for문 , df.loc[i,열], 조건으로 행 그리고 go.Table(fill_clolor),fig.write_html, add_section만 활용
# 조건2 아래내용을 확인하여 출력 
# 2-1 data/rele_table.csv를 읽고 첫 열을 뺀 나머지 열 이름을 역할 목록으로 
# 2-2 단계마다 개수를 세어 '주관 수 ' 열 추가 
# 2-3 주관 수가 1이 아닌 단계 이름을 리스트로 모아 출력 
# 2-4 문제마다  
# ------------------------------------------------------------------------------------------------------------

