# 슬라이드 35. 종합 실습 - ⑤ 이벤트 통계 보고서 (학생용)
#
# ■ 문제  구역별 집계표와 시간대별 차트를 만들어 검산하고, 표와 그래프가 한 화면에 나오는 보고서로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - groupby, agg, reindex, to_csv
#   - px.bar, px.line, fig.to_html(full_html=False)
#   - table.to_html, 파일 쓰기, 비교 연산, 함수
#
# ■ 할 일
#   ① 구역별 집계표(건수, 비율, 1위 유형)를 만들어 zone_summary.csv로 저장
#   ② 시간대별 24줄 표를 만들어 hour_summary.csv로 저장
#   ③ 구역별 막대그래프와 시간대별 선그래프 만들기
#   ④ 검산 : 원본, 구역표, 시간표, 두 그래프의 합계가 모두 같은지 확인
#   ⑤ 제목, 기간, 표, 그래프 2개, 해석 2줄을 event_report.html 한 파일로 저장
#   ⑥ 검산이 맞지 않으면 보고서를 만들지 않고 이유 출력
#
# ■ 출력 예
#   검산 [원본, 구역표, 시간표, 막대, 선]: [117, 117, 117, 117, 117]
#      구역  건수 가장_많은_유형   비율
#     A구역  52  위험구역 침범 44.4
#     B구역  31  안전모 미착용 26.5
#     C구역  18  안전모 미착용 15.4
#     출입구  12   출입 미승인 10.3
#   구역 미상   4  위험구역 침범  3.4
#   [보고] A구역이 52건(44.4%)으로 가장 많고, 주로 위험구역 침범입니다.
#   [보고] 14시에 14건으로 가장 많습니다. 작업 인원과 가동 시간은 반영하지 않은 건수입니다.
#   저장: ['zone_summary.csv', 'hour_summary.csv', 'event_report.html']
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 그래프를 글자로 : fig.to_html(full_html=False)
#   • 두 번째 그래프는 include_plotlyjs=False로 가볍게
#   • 1위 유형 : value_counts().index[0]
#   • 합계를 리스트에 모아 len(set(합계)) == 1로 비교
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import pandas as pd
import plotly.express as px

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요
