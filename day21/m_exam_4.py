"""
종합실습 4. 담당자가 보이는 구성도
① 상자 6개를 왼쪽에서 오른쪽으로 배치하고 사이에 화살표
② 상자 안에 이름(굵게)과 하는 일 두 줄
③ 상자 아래에 "담당: ○○", 그 아래 빨간 글자로 "확인: ○○"
④ 사람이 하는 단계는 주황, 장치는 파랑
⑤ 담당자별 상자 수와 사람 단계 수 출력
⑥ safety_note/day21/site_diagram.html로 저장하고, 문서 2절에 확정으로 넣기 (내 판단 한 문장)
"""
import os
import plotly.graph_objects as go
from daily_report import add_section

# 주어진 데이터
boxes = [
    {"이름": "통로 카메라 2대", "일": "영상 수집", "담당": "관제 엔지니어", "확인": "야간 화질", "사람": False},
    {"이름": "분석 서버", "일": "사람·지게차 감지", "담당": "관제 엔지니어", "확인": "야간 놓친 수", "사람": False},
    {"이름": "판정 규칙", "일": "5초 이상·미착용", "담당": "안전관리자", "확인": "작업 표준 일치", "사람": False},
    {"이름": "경광등·관제 화면", "일": "10초 내 알림", "담당": "관제 요원", "확인": "도착 시간", "사람": False},
    {"이름": "현장 조치", "일": "지게차 정지", "담당": "관리감독자", "확인": "조치 완료 기록", "사람": True},
    {"이름": "주간 보고", "일": "건수·조치율", "담당": "안전관리자", "확인": "주간 건수", "사람": True},
]
W, GAP = 1.8, 0.5                                      # 상자 너비(1.8), 상자 사이 간격(0.5)
FOLDER = os.path.join("safety_note", "day21")

# 여기에 코드를 작성하세요
fig = go.Figure()                                      # plotly의 go.Figure()로 빈 구성도 도화지를 만든다

# ①~④ enumerate()로 상자 번호(i)와 정보 딕셔너리(b)를 함께 꺼내 상자·글자·화살표를 그린다
for i, b in enumerate(boxes):                          # enumerate(boxes)로 인덱스(0~5)와 상자 딕셔너리를 차례대로 꺼낸다
    x0 = i * (W + GAP)                                 # i번째 상자의 왼쪽 끝 x좌표 = 순서 * (너비 + 간격)
    fill = "#FFF4E5" if b["사람"] else "#EEF1FF"       # 사람이 하는 단계는 연주황(#FFF4E5), 장치는 연파랑(#EEF1FF)으로 채운다
    line = "#E08600" if b["사람"] else "#5D77FB"       # 테두리 색도 사람=주황, 장치=파랑으로 맞춘다

    # ①·④ 사각형 상자 그리기
    fig.add_shape(                                     # fig.add_shape()로 사각형(rect) 도형을 도화지에 추가한다
        type="rect",                                   # 도형 종류: 직사각형
        x0=x0, y0=0,                                   # 왼쪽 아래 꼭짓점 좌표
        x1=x0 + W, y1=1,                               # 오른쪽 위 꼭짓점 좌표 (너비 W, 높이 1)
        fillcolor=fill,                                # 상자 내부 채우기 색
        line=dict(color=line, width=2),                # 상자 테두리 색과 두께
    )

    # ② 상자 안에 이름(굵게)과 하는 일 두 줄 표시
    fig.add_annotation(                                # fig.add_annotation()으로 상자 중앙에 텍스트를 넣는다
        x=x0 + W / 2, y=0.5,                           # 상자 정가운데 좌표
        text=f"<b>{b['이름']}</b><br>{b['일']}",        # <b>로 이름을 굵게, <br>로 줄바꿈해 하는 일을 두 줄로 적는다
        showarrow=False,                               # 글자만 표시하고 화살표는 숨긴다
        font=dict(size=12, color="#222222"),           # 글자 크기와 색상 설정
    )

    # ③ 상자 아래에 "담당: ○○" 표시
    fig.add_annotation(                                # 상자 바로 아래 줄에 담당자 이름을 표시한다
        x=x0 + W / 2, y=-0.25,                         # 상자 아래쪽 중앙 위치
        text=f"담당: {b['담당']}",                      # f-string으로 담당자 이름 표시
        showarrow=False,                               # 화살표 없음
        font=dict(size=11, color="#333333"),           # 글자 크기와 색상
    )

    # ③ 그 아래 빨간 글자로 "확인: ○○" 표시
    fig.add_annotation(                                # 담당자 아래 줄에 핵심 확인 항목을 빨간색으로 강조한다
        x=x0 + W / 2, y=-0.52,                         # 담당자 글자 아래 위치
        text=f"확인: {b['확인']}",                      # f-string으로 확인 항목 표시
        showarrow=False,                               # 화살표 없음
        font=dict(size=11, color="#E53935"),           # 빨간색(#E53935) 글자로 강조
    )

    # ① 마지막 상자가 아니면 다음 상자로 이어지는 화살표 추가
    if i < len(boxes) - 1:                             # 마지막 상자(인덱스 5) 뒤에는 화살표를 그리지 않는다
        fig.add_annotation(                            # 시작점(ax, ay)에서 끝점(x, y)으로 향하는 화살표를 추가한다
            x=x0 + W + GAP, y=0.5,                     # 화살표 끝점: 다음 상자의 왼쪽 중앙
            ax=x0 + W, ay=0.5,                         # 화살표 시작점: 현재 상자의 오른쪽 중앙
            xref="x", yref="y",                        # 끝점 좌표를 그래프 x, y축 기준으로 지정
            axref="x", ayref="y",                      # 시작점 좌표도 그래프 x, y축 기준으로 지정 (빼면 화살표가 엉뚱한 곳에 그려짐)
            text="",                                   # 화살표 위 글자 없음
            showarrow=True,                            # 화살표 보이기
            arrowhead=3,                               # 화살표 촉 모양 지정
            arrowwidth=2,                              # 화살표 선 두께
            arrowcolor="#555555",                      # 화살표 색상
        )

# 축 눈금을 숨기고 전체 레이아웃 크기와 제목을 정리한다
fig.update_xaxes(visible=False, range=[-0.3, len(boxes) * (W + GAP)])  # x축 눈금 숨기고 6개 상자가 다 보이게 범위 지정
fig.update_yaxes(visible=False, range=[-0.8, 1.35])                     # y축 눈금 숨기고 담당·확인 글자가 안 잘리게 범위 지정
fig.update_layout(                                     # update_layout()으로 제목·배경색·전체 크기를 지정한다
    title="새 물류센터 AI 관제 시스템 구성도 (파랑: 장치, 주황: 사람)",
    plot_bgcolor="white",                              # 배경색을 깔끔한 흰색으로 지정
    width=1250,                                        # 전체 그림 너비
    height=360,                                        # 전체 그림 높이
)

# ⑤ 담당자별 상자 수와 사람이 하는 단계를 계산해 출력한다
owner_counts = {}                                      # 담당자별 상자 수를 셀 빈 딕셔너리
person_steps = []                                      # 사람이 하는 단계 이름을 모을 빈 리스트
for b in boxes:                                        # 상자 6개를 순서대로 확인한다
    owner = b["담당"]                                   # 현재 상자의 담당자 이름 꺼내기
    owner_counts[owner] = owner_counts.get(owner, 0) + 1  # get(owner, 0)으로 기존 수에 1을 더해 누적한다
    if b["사람"]:                                      # 사람 단계(True)이면
        person_steps.append(b["이름"])                  # person_steps 리스트에 단계 이름을 추가한다

print("담당자별 상자 수:", owner_counts)                 # 담당자별 상자 수 딕셔너리 출력
print("사람이 하는 단계:", person_steps)                 # 사람이 하는 단계 리스트 출력

# ⑥ safety_note/day21/site_diagram.html로 저장하고, 문서 2절에 확정으로 넣는다
os.makedirs(FOLDER, exist_ok=True)                     # os.makedirs()로 저장 폴더를 만든다 (이미 있어도 오류 없이 통과)
fig.write_html(os.path.join(FOLDER, "site_diagram.html"))  # write_html()로 구성도를 HTML 파일로 저장한다
print("저장: site_diagram.html")                        # 저장 완료 메시지 출력

# 문서 2절("우리 관제 구성도")에 확정 상태로 구성도와 내 판단 한 문장을 넣는다
opinion = (                                            # 문서 2절에 들어갈 내 판단 한 문장
    f"전체 {len(boxes)}단계 중 장치 4단계(파랑)와 사람 {len(person_steps)}단계(주황: {', '.join(person_steps)})의 "
    "담당자와 확인 항목을 한 그림에 정리해, 새 물류센터 도입 시 업체·현장·관제 간 빠지는 역할이 없도록 했다."
)
add_section(2, "확정", fig=fig, opinion=opinion)        # daily_report의 add_section()으로 2절을 '확정' 상태로 반영한다
