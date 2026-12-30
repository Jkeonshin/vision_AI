# 종합 실습 ①. 법령 근거와 관제 기능 대응표 완성
# 목표: 조항표(data/law_articles.csv)와 관제 기능표를 조항 기준으로 병합해 근거·담당 누락을 찾고,
#       완성된 대응표를 CSV/HTML로 저장하며 문서 2절을 "확정" 상태로 반영한다.
import os
import pandas as pd
import plotly.graph_objects as go
from daily_report import add_section

# 작업 경로를 워크스페이스 루트(C:\workspace)로 맞춰 data와 safety_note가 항상 같은 위치에서 동작하게 한다
base_dir = os.path.dirname(os.path.abspath(__file__))  # 현재 파일(m_exam_1.py)이 있는 폴더 경로
workspace_dir = os.path.abspath(os.path.join(base_dir, "..", ".."))  # C:\workspace 경로
if os.path.isdir(os.path.join(workspace_dir, "safety_note")):
    os.chdir(workspace_dir)                            # C:\workspace 기준으로 경로 통일

# 주어진 데이터
articles = pd.read_csv("data/law_articles.csv", encoding="utf-8-sig")  # 법령 조항표 불러오기 (14개 조항)
funcs = pd.DataFrame([                                 # 관제 기능 8개와 조항·역할 목록
    ["위험구역 침범 경보", "안전보건규칙 제20조", "출입 금지 구역 진입을 알린다", "출입 통제·조치"],
    ["보호구 미착용 경보", "안전보건규칙 제32조", "미착용 장면과 시각을 남긴다", "보호구 지급·착용 지도"],
    ["난간 밖 신체 감지", "안전보건규칙 제42조", "난간 너머로 나간 순간을 알린다", "난간 보수·작업 중지"],
    ["급박한 위험 연락", "산안법 제51조", "관리감독자에게 바로 연락한다", "작업중지·대피 결정"],
    ["경보 다발 구역 통계", "산안법 제36조", "위험성평가 근거를 만든다", "평가·감소 대책 수립"],
    ["반기 경보·조치 보고", "중처법 시행령 제4조", "반기 현황을 정리한다", "점검·개선 지시"],
    ["재해 영상 보존", "산안법 제57조", "사고 전후 영상을 보존 표시한다", ""],
    ["영상 열람 요청 처리", "개인정보보호법 제35조", "요청과 처리일을 기록한다", "10일 안에 열람·가림 처리"],
], columns=["관제 기능", "조항", "관제가 돕는 것", "사람이 할 일"])
FOLDER = os.path.join("safety_note", "day22")          # 산출물을 저장할 폴더 경로

# 1. ① 조항표(data/law_articles.csv)를 읽어 조항 수 출력
print("조항표:", len(articles), "개 조항")             # 읽어 온 조항표의 전체 행 수 출력

# 2. ② 기능표와 조항표를 '조항' 열 기준으로 왼쪽 병합(how='left')해 법령·제목·의무 주체를 채운다
law_map = funcs.merge(                                 # 기능표(왼쪽)의 모든 행을 남기고 조항표 정보를 붙인다
    articles[["조항", "법령", "제목", "의무 주체"]],   # 조항표에서 필요한 4개 열만 선택해 병합한다
    on="조항",                                         # 기준 열: "조항"
    how="left",                                        # 조항표에 없는 조항은 NaN으로 남긴다
)
print(law_map[["관제 기능", "조항", "제목", "의무 주체"]].to_string(index=False))  # 병합 결과 핵심 열 출력

# 3. ③ 조항표에 없는 조항을 근거로 쓴 기능(제목이 빈 칸, NaN)을 찾아 출력
no_article = law_map[law_map["제목"].isna()]           # isna()로 조항표와 짝이 맞지 않아 제목이 NaN인 행을 고른다
no_article_list = list(zip(no_article["관제 기능"], no_article["조항"]))  # (관제 기능, 조항) 튜플 리스트 생성
print("조항표에 없는 근거:", no_article_list)          # 조항표에 없는 근거 기능 출력

# 4. ④ 사람이 할 일이 빈 칸("")인 기능을 찾아 출력
no_human = list(law_map[law_map["사람이 할 일"] == ""]["관제 기능"])  # "사람이 할 일"이 빈 문자열인 행의 기능 이름 추출
print("사람이 할 일이 빈 기능:", no_human)              # 담당자/역할이 비어 있는 기능 출력

# 5. ⑤ 의무 주체별 기능 수 출력
owner_counts = {k: int(v) for k, v in law_map.groupby("의무 주체").size().items()}  # groupby().size()로 의무 주체별 건수 집계
print("의무 주체별:", owner_counts)                    # 의무 주체별 기능 수 딕셔너리 출력

# 6. ⑥ 대응표를 safety_note/day22/law_map.csv로 저장
os.makedirs(FOLDER, exist_ok=True)                     # safety_note/day22 폴더가 없으면 생성한다
law_map.to_csv(os.path.join(FOLDER, "law_map.csv"), index=False, encoding="utf-8-sig")  # 한글 깨짐 방지(utf-8-sig)로 CSV 저장

# 7. ⑦ 관리자 보고 두 줄 출력 (완성된 기능 수, 고칠 곳)
done_cnt = int((law_map["제목"].notna() & (law_map["사람이 할 일"] != "")).sum())  # 제목과 사람이 할 일이 모두 있는 완성 기능 수
missing_articles = list(no_article["조항"])            # 조항표에 추가가 필요한 조항 목록
print("[관리자 보고]")                                 # 관리자 보고 제목 출력
print(f"관제 기능 {len(law_map)}개 중 {done_cnt}개는 근거와 담당이 모두 정리됐다.")
print(f"{missing_articles}은 원문을 확인해 조항표에 추가하고, {no_human}은 담당자를 정한다.")

# 8. ⑧ 결과를 Plotly 표(go.Table)로 그려 safety_note/day22/c1_law_map.html로 저장하고 문서 2절에 확정으로 넣기
table_df = law_map[["관제 기능", "조항", "의무 주체", "관제가 돕는 것", "사람이 할 일"]].copy()  # 표에 표시할 5개 열 복사
table_df["의무 주체"] = table_df["의무 주체"].fillna("(조항표에 없음)")  # 조항표에 없는 행은 "(조항표에 없음)"으로 표시

# 조항표에 없거나(제목 NaN) 사람이 할 일이 비어 있는 행은 빨간색(#FFD6D6), 정상 행은 흰색(#FFFFFF)으로 지정
row_colors = [
    "#FFD6D6" if (pd.isna(title) or human == "") else "#FFFFFF"
    for title, human in zip(law_map["제목"], law_map["사람이 할 일"])
]
cols = list(table_df.columns)                          # 표 머리글 열 목록

fig = go.Figure(                                       # Plotly 표 도화지 생성
    go.Table(
        columnwidth=[130, 140, 100, 190, 160],         # 각 열의 상대 너비 설정
        header=dict(                                   # 표 머리글 스타일 설정
            values=cols,                               # 5개 열 이름을 머리글에 넣는다
            fill_color="#33395C",                      # 진한 남색 배경
            font=dict(color="white", size=13),         # 흰색 글자
            align="center",                            # 머리글 가운데 정렬
            height=34,                                 # 머리글 높이
        ),
        cells=dict(                                    # 표 본문 셀 스타일 설정
            values=[table_df[c] for c in cols],        # 각 열의 값을 열 단위로 전달
            fill_color=[row_colors] * len(cols),       # 고칠 곳 행만 빨간 배경 적용
            align="left",                              # 본문 왼쪽 정렬
            height=32,                                 # 행 높이 32px
            font=dict(color="#222222", size=12),       # 본문 글자색 및 크기
        ),
    )
)
fig.update_layout(                                     # 표 제목과 크기 설정
    title="법령 근거와 관제 기능 대응표 (빨간 행은 고칠 곳)",
    width=1050,                                        # 표 가로 너비
    height=400,                                        # 표 세로 높이
)

fig.write_html(os.path.join(FOLDER, "c1_law_map.html"))  # safety_note/day22/c1_law_map.html로 저장

opinion = (                                            # 문서 2절 확정 판단 한 문장
    f"관제 기능 {len(law_map)}개 중 {done_cnt}개는 근거와 담당이 정리되었으므로, "
    f"{missing_articles} 원문을 조항표에 보완하고 {no_human} 담당자를 지정해 대응표를 완성한다."
)
add_section(2, "확정", fig=fig, opinion=opinion)       # daily_report의 add_section()으로 문서 2절을 "확정"으로 반영한다
