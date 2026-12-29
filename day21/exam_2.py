"""
실습. 도입 사례 조사표 만들기
① data/cases.csv를 읽어 사례 수 출력
② 내가 조사한 사례 한 건을 표의 맨 아래에 추가 (열 7개 순서 그대로)
③ 효과 열에 숫자가 들어 있는 사례만 골라 출력
④ 업종별 사례 수 출력
⑤ out/my_cases.csv로 저장하고 저장한 사례 수 출력
⑥ 결과를 그려 out/p2_case_table.html로 저장하고, 문서 1절에 확정으로 넣기 (내 판단 한 문장)
확인: 처음 4건 -> 추가 후 5건, 숫자가 있는 효과 3건
"""
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 주어진 데이터
df = pd.read_csv("data/cases.csv", encoding="utf-8-sig")
my_case = ["공공 지하철역 안전 관제", "공공", "쓰러짐·배회", "역무실 관제 요원",
           "쓰러짐 알림을 10초 안에 받음", "사람이 많은 시간에 가림", "조사 기사 이름과 날짜"]   # 예시 - 내가 조사한 사례로 바꾼다


# 여기에 코드를 작성하세요
# ① data/cases.csv를 읽어 처음 사례 수를 출력한다
print("처음 사례 수:", len(df))                      # len(df)로 데이터프레임의 행(사례) 개수를 세어 출력한다

# ② 내가 조사한 사례 한 건(my_case)을 표의 맨 아래에 추가한다 (열 7개 순서 그대로)
df.loc[len(df)] = my_case                           # df.loc[len(df)]로 맨 끝 번호 위치에 새 행 1건을 추가한다
print("추가 후 사례 수:", len(df))                   # 추가한 뒤 전체 사례 수(5건)를 출력한다

# ③ 효과 열에 숫자가 들어 있는 사례만 골라 출력한다
has_number = df[df["효과"].str.contains(r"\d", na=False)]  # str.contains(r"\d")로 숫자(0~9)가 포함된 행만 True로 골라낸다 (na=False는 빈 칸 오류 방지)
print("숫자로 효과를 말한 사례", len(has_number), "건")    # 숫자가 포함된 사례 개수(3건)를 출력한다
print(has_number[["사례", "효과"]])                        # 골라낸 행에서 "사례"와 "효과" 두 열만 뽑아 출력한다

# ④ 업종별 사례 수를 출력한다
by_industry = df.groupby("업종", sort=False).size().rename("count")  # groupby("업종").size()로 업종별 건수를 세고, 시리즈 이름을 count로 맞춘다
print(by_industry)                                  # 업종별 사례 수 결과를 출력한다

# ⑤ out/my_cases.csv로 저장하고 저장한 사례 수를 출력한다
os.makedirs("out", exist_ok=True)                   # os.makedirs()로 out 폴더를 만든다 (이미 있어도 오류 없이 통과)
df.to_csv("out/my_cases.csv", index=False, encoding="utf-8-sig")  # to_csv()로 CSV 저장 (index=False는 행 번호 제외, utf-8-sig는 엑셀 한글 깨짐 방지)
print("저장:", len(df), "건")                        # 저장한 전체 사례 수(5건)를 출력한다

# ⑥ 결과를 표(go.Table)로 그려 out/p2_case_table.html로 저장하고, 문서 1절에 확정으로 넣는다
fig = go.Figure(                                    # plotly의 go.Figure()로 그래프/표 도화지를 만든다
    go.Table(                                       # go.Table()로 표 모양 시각화를 구성한다
        header=dict(                                # header: 표 맨 위 제목 줄(열 이름) 스타일 설정
            values=list(df.columns),                # df.columns를 리스트로 바꿔 열 이름 7개를 머리글에 넣는다
            fill_color="#5D77FB",                   # 머리글 배경색을 파란색 계열로 지정한다
            font=dict(color="white"),               # 머리글 글자색을 흰색으로 지정한다
        ),
        cells=dict(                                 # cells: 표 본문 칸 내용과 스타일 설정
            values=[df[c] for c in df.columns],     # 리스트 컴프리헨션으로 각 열의 데이터를 열 단위로 꺼내 넣는다
            align="left",                           # 글자를 왼쪽 정렬한다
            height=30,                              # 각 행의 높이를 30px로 맞춘다
        ),
    )
)
fig.update_layout(                                  # update_layout()으로 표 전체 제목과 크기를 지정한다
    title=f"AI 관제 도입 사례 조사표 (총 {len(df)}건 · 수치 효과 {len(has_number)}건)",  # f-string으로 제목에 건수를 표시한다
    width=1050,                                     # 표 너비 설정
    height=420,                                     # 표 높이 설정
)
fig.write_html("out/p2_case_table.html")            # write_html()로 브라우저에서 열 수 있는 HTML 파일로 저장한다

# 문서 1절("다른 회사의 도입 사례")에 확정 상태로 표와 내 판단 한 문장을 넣는다
opinion = (                                         # f-string으로 문서 1절에 들어갈 내 판단 한 문장을 작성한다
    f"총 {len(df)}개 도입 사례 중 {len(has_number)}건이 감지 시간 단축이나 감지 건수 등 숫자로 효과를 증명하고 있어, "
    "우리 현장도 목표 수치(알림 시간·오탐률)를 정해 단계적으로 도입할 근거가 충분하다."
)
add_section(1, "확정", fig=fig, opinion=opinion)     # daily_report의 add_section()으로 1절을 '확정' 상태로 보고서 HTML에 반영한다


