# 예제 3. 영상 요청 검토 - 누가, 무엇에 쓰려는지에 따라 허용/조건부/보류/거절 판정
import os                                                    # 폴더 생성 등 운영체제 기능을 쓰기 위해 불러온다
import pandas as pd                                            # CSV 데이터를 표(DataFrame)로 다루기 위해 불러온다
import plotly.graph_objects as go                              # Plotly 표(go.Table)를 그리기 위해 불러온다


def decide(r):                                                 # 영상 요청 한 행(r)을 받아 (판정, 조건) 튜플을 돌려주는 함수
    if "근태" in r["목적"]:                                    # 목적에 "근태"가 들어가면 안전 목적 외 이용이므로
        return "거절", "설치 목적(안전) 밖 이용"               # 즉시 거절 판정과 사유를 반환한다
    if r["본인 영상"] == "Y":                                  # 정보주체(찍힌 본인)의 열람 요청이면
        return "허용", "10일 이내, 다른 사람은 가림"           # 10일 이내 제공·타인 비식별 조건으로 허용한다
    if r["법적 근거"] == "Y":                                  # 영장·조사 권한 등 법적 근거가 있는 요청이면
        return "허용", "필요한 시간·카메라만, 제공 기록"       # 최소 범위 제공 및 제공 기록 보관 조건으로 허용한다
    if r["동의"] == "Y" or r["비식별"] == "Y":                 # 본인 동의가 있거나 얼굴 등을 비식별 처리하면
        return "조건부", "동의 범위 또는 가린 영상만"          # 동의 범위 또는 비식별 영상만 제공하는 조건부 판정
    return "보류", "개인정보 보호책임자 검토"                  # 위 기준 어디에도 해당하지 않으면 보호책임자 검토로 보류한다


# 영상 요청 CSV 파일 불러오기
reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig")

# 각 요청 행마다 decide() 함수를 실행해 (판정, 조건) 결과를 구한다
results = [decide(reqs.loc[i]) for i in range(len(reqs))]      # 0번 행부터 마지막 행까지 순회하며 판정 수행
reqs["판정"], reqs["조건"] = [x[0] for x in results], [x[1] for x in results]  # 판정과 조건을 각각 새 열로 추가한다

# 핵심 열만 인덱스 없이 콘솔에 깔끔하게 출력
print(reqs[["요청ID", "요청자", "목적", "판정", "조건"]].to_string(index=False))

# 판정 결과에 따른 행 배경색 지정 (허용: 연초록, 조건부: 연주황, 보류: 연회색, 거절: 연빨강)
color = {"허용": "#E7F5EC", "조건부": "#FFF4E5", "보류": "#F1F3F5", "거절": "#FFD6D6"}
cols = ["요청ID", "요청자", "목적", "판정", "조건"]            # 표에 표시할 열 목록

# Plotly 표(go.Table) 생성
fig = go.Figure(
    go.Table(
        columnwidth=[70, 150, 170, 70, 230],                   # 각 열의 상대 너비 설정
        header=dict(                                           # 표 머리글 스타일 설정
            values=cols,                                       # 열 이름을 머리글에 넣는다
            fill_color="#33395C",                              # 머리글 배경색(진한 남색)
            font=dict(color="white"),                          # 머리글 글자색(흰색)
        ),
        cells=dict(                                            # 표 본문 셀 스타일 설정
            values=[reqs[c] for c in cols],                    # 각 열의 데이터를 열 단위로 전달한다
            align="left",                                      # 셀 내용 왼쪽 정렬
            height=30,                                         # 행 높이 30px
            fill_color=[[color[j] for j in reqs["판정"]]] * len(cols),  # 판정별 행 배경색을 모든 열에 동일 적용
        ),
    )
)
fig.update_layout(                                             # 표 제목과 전체 크기 설정
    title="영상 요청 검토 - 누가, 무엇에 쓰려는지가 판정을 바꾼다",
    width=1000,                                                # 가로 너비
    height=470,                                                # 세로 높이
)

os.makedirs("out", exist_ok=True)                              # out 폴더가 없으면 생성한다
fig.write_html("out/video_request.html")                       # 완성된 표를 out/video_request.html로 저장한다
