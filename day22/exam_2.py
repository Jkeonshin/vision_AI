# 문제
# 왜 하나 업체가 준 기능 목록에 얼굴 인식이 들어 있다. 근거 없는 기능을 켜면 안전하자고 한 일이 다른 법을 어긴다
# 사용할 것 pd.DataFrame, 조건으로 행 고르기, len • 리스트 컴프리헨션, not in • go.Table(ceIIs fill-color), fig.write-html, add-section
# 0 근거가 빈 간(|||')인 기능을 찾아 출력
# 0 사람이 할 일이 빈 간인 기능을 찾아 출력
# 0 duties(꼭 대응해야 할 조항) 중 대응표의 근거 열에 없는 조항을 찾아 출력
# 0 근거가 없는 기능은 "도입 보류" 사람이 할 일이 빈 기능은 "담당 지정 필요로 판정 열을 만들어 출력
# 0 문제 수 합계를 관리자 보고 한 줄로 출력
# 0 결과를 그려 out/p2-map-gap.html로 저장하고, 문서 2절에 초안으로 넣기 (내 판단 한 문장)
# 확인: 근거 없음 1개(얼굴로 작업자 신원 확인), 사람이 할 일 빈 간 2개, 대응 기능이 없는 의무 1개(산안법 제51조)

# """
# 출력 예
# 근거 없는 기능: ['얼굴로 작업자 신원 확인']
# 사람이 할 일이 빈 기능: ['얼굴로 작업자 신원 확인', '경보 처리 기록 보관']
# 대응 기능이 없는 의무: ['산안법 제51조']
#         관제 기능       판정
#    위험구역 침범 경보       정상
#    보호구 미착용 경보       정상
# 얼굴로 작업자 신원 확인    도입 보류
#   경보 다발 구역 통계       정상
#   경보 처리 기록 보관 담당 지정 필요
# [관리자 보고] 대응표 문제 4건 - 근거 없는 기능은 보류, ['산안법 제51조']에 대응할 연락 기능 추가 필요
# """
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 주어진 데이터
df = pd.DataFrame([
    ["위험구역 침범 경보", "안전보건규칙 제20조", "출입 통제·조치"],
    ["보호구 미착용 경보", "안전보건규칙 제32조", "보호구 지급·착용 지도"],
    ["얼굴로 작업자 신원 확인", "", ""],
    ["경보 다발 구역 통계", "산안법 제36조", "평가·감소 대책 수립"],
    ["경보 처리 기록 보관", "중처법 시행령 제4조", ""],
], columns=["관제 기능", "근거", "사람이 할 일"])
duties = ["안전보건규칙 제20조", "안전보건규칙 제32조", "산안법 제36조", "산안법 제51조", "중처법 시행령 제4조"]

# 여기에 코드를 작성하세요

# 1. ① 근거가 빈 칸("")인 기능을 찾아 출력
no_law = list(df[df["근거"] == ""]["관제 기능"])               # "근거" 열이 빈 문자열("")인 행을 골라 관제 기능 이름만 리스트로 뽑는다
print("근거 없는 기능:", no_law)                                # 근거 없는 기능 목록 출력

# 2. ② 사람이 할 일이 빈 칸("")인 기능을 찾아 출력
no_human = list(df[df["사람이 할 일"] == ""]["관제 기능"])      # "사람이 할 일" 열이 빈 문자열("")인 행의 관제 기능 이름을 리스트로 뽑는다
print("사람이 할 일이 빈 기능:", no_human)                      # 사람이 할 일이 빈 기능 목록 출력

# 3. ③ 꼭 대응해야 할 조항(duties) 중 대응표의 근거 열에 없는 조항 찾기
mapped_laws = list(df["근거"])                                  # 대응표의 "근거" 열 값을 리스트로 만든다
missing_duties = [d for d in duties if d not in mapped_laws]    # 리스트 컴프리헨션과 not in으로 대응표에 빠진 의무 조항을 찾는다
print("대응 기능이 없는 의무:", missing_duties)                 # 대응 기능이 없는 의무 조항 출력

# 4. ④ 판정 열 만들기 (근거 없음 -> 도입 보류, 사람이 할 일 비어 있음 -> 담당 지정 필요, 나머지 -> 정상)
df["판정"] = [                                                  # 리스트 컴프리헨션으로 각 행의 판정 결과를 만들어 새 열로 추가한다
    "도입 보류" if law == "" else ("담당 지정 필요" if human == "" else "정상")
    for law, human in zip(df["근거"], df["사람이 할 일"])       # "근거"와 "사람이 할 일"을 행 단위로 짝지어 확인한다
]
print(df[["관제 기능", "판정"]].to_string(index=False))         # 관제 기능과 판정 열만 인덱스 없이 깔끔하게 출력한다

# 5. ⑤ 문제 수 합계를 계산해 관리자 보고 한 줄 출력
total_issues = len(no_law) + len(no_human) + len(missing_duties)  # len()으로 근거 없음(1) + 담당 비어 있음(2) + 빠진 의무(1) 합계(4)를 구한다
report_line = f"[관리자 보고] 대응표 문제 {total_issues}건 - 근거 없는 기능은 보류, {missing_duties}에 대응할 연락 기능 추가 필요"  # 출력 예 형식의 보고 문장 생성
print(report_line)                                              # 관리자 보고 한 줄 출력

# 6. ⑥ 결과를 Plotly 표(go.Table)로 그려 out/p2_map_gap.html로 저장하고 문서 2절에 초안으로 넣기
row_colors = [                                                  # 판정 상태에 따라 행 배경색을 다르게 지정한다
    "#FFE5E5" if st == "도입 보류" else ("#FFF3E0" if st == "담당 지정 필요" else "#FFFFFF")
    for st in df["판정"]                                        # 도입 보류: 연한 빨강, 담당 지정 필요: 연한 주황, 정상: 흰색
]
cell_colors = [row_colors for _ in df.columns]                  # go.Table 셀 색상 형식에 맞춰 열 개수만큼 반복한다

fig = go.Figure(                                                # Plotly 그래프 도화지를 만든다
    go.Table(                                                   # 표(go.Table) 객체를 생성한다
        header=dict(                                            # 표 머리글 스타일 설정
            values=list(df.columns),                            # DataFrame의 열 이름을 머리글로 넣는다
            fill_color="#5D77FB",                               # 머리글 배경색(파란색)
            font=dict(color="white", size=13),                  # 머리글 글자색(흰색) 및 크기
        ),
        cells=dict(                                             # 표 본문 셀 스타일 설정
            values=[df[c] for c in df.columns],                 # 각 열의 데이터를 열 단위로 전달한다
            fill_color=cell_colors,                             # 판정 결과에 따른 행 배경색 적용
            align="left",                                       # 셀 내용 왼쪽 정렬
            height=30,                                          # 행 높이 30px
        ),
    )
)
fig.update_layout(                                              # 표 제목과 크기 설정
    title=f"관제 기능과 법령 근거 대응표 점검 (문제 {total_issues}건)",
    width=950,                                                  # 표 가로 너비
    height=320,                                                 # 표 세로 높이
)

os.makedirs("out", exist_ok=True)                               # out 폴더가 없으면 생성한다
fig.write_html("out/p2_map_gap.html")                           # 완성된 표를 out/p2_map_gap.html로 저장한다

opinion = (                                                     # 문서 2절에 넣을 내 판단 한 문장
    f"법령 근거가 없는 {no_law}은 도입을 보류하고, "
    f"대응 기능이 빠진 {missing_duties} 연락 기능 추가와 {no_human}의 담당자 지정을 우선 진행해야 한다."
)
add_section(2, "초안", fig=fig, opinion=opinion)                # daily_report의 add_section()으로 문서 2절에 초안으로 넣는다
