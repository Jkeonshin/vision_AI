# 슬라이드 34. 종합 실습 - ⑤ 검색·통계 대시보드 (학생용)
#
# ■ 문제  조건을 바꾸면 요약, 목록, 차트가 함께 바뀌고, 결과가 없으면 비운 뒤 이유를 알려 주는 대시보드를 완성한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - from dashboard_core import ... (종합 실습 ①)
#   - gr.Blocks, Row, Tab, DateTime, Dropdown, Dataframe, Plot, Button
#   - gr.on, click, 전체 조건 시험, if __name__ == '__main__'
#
# ■ 할 일
#   ① dashboard_core의 함수만 불러 쓰고, 이 파일에는 화면과 연결만 두기
#   ② update : 안내가 있으면 안내만 보여 주고 목록과 차트 비우기
#   ③ 위에 조건 네 개와 버튼 두 개, 가운데 요약, 아래에 탭 세 개 배치
#   ④ 처음 열 때와 '조회'를 누를 때 같은 함수로 갱신
#   ⑤ '조건 초기화'를 누르면 조건을 처음 값으로 되돌리고 다시 조회
#   ⑥ 모든 구역과 유형 조합에서 목록과 두 차트의 합계가 같은지 시험
#
# ■ 출력 예
#   2026-11-02 / 2026-11-13 / 전체 / 전체 → 117건, 하루 평균 9.8건, 가장 많은 구역 A구역 (52건)
#   2026-11-02 / 2026-11-06 / B구역 / 전체 → 17건, 하루 평균 3.4건, 가장 많은 구역 B구역 (17건)
#   2026-11-07 / 2026-11-08 / 전체 / 전체 → 조건에 맞는 기록이 없습니다. 기간이나 조건을 넓혀 보세요
#   조합 30 개 중 합계 일치 22 / 결과 없음 8
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 조건 칸 네 개를 리스트에 담아 inputs로 쓴다
#   • 초기화 다음에 조회 : clear.click(...).then(update, 조건, 결과)
#   • 처음 값은 자료의 첫날과 마지막 날
#   • 0건인 조합은 목록이 0줄, 차트 두 개가 None이어야 한다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건, 조건의 처음 값)
events = es.load_events("data/events.csv")
ALL = "전체"
FIRST = (f"{events['시각'].min():%Y-%m-%d}", f"{events['시각'].max():%Y-%m-%d}", ALL, ALL)
zones = [ALL] + sorted(events["구역"].unique())
kinds = [ALL] + sorted(events["유형"].unique())

# 여기에 코드를 작성하세요
