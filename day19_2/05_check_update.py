# 슬라이드 25. 실습 - 잘못된 조회 함수 찾아내기 (학생용)
#
# ■ 문제  같은 일을 하는 조회 함수 네 개를 모든 조건으로 시험해, 어떤 조건에서 무엇이 틀리는지 찾아낸다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - for문 세 겹, try / except, 딕셔너리
#   - es.filter_events, es.count_by_hour, len, sum
#   - 함수를 매개변수로 넘기기, 리스트
#
# ■ 할 일
#   ① 기간 2가지 x 구역 6가지 x 유형 5가지 = 60개 조건 만들기
#   ② 조건마다 바른 건수를 구해 함수의 목록 건수, 차트 합계와 비교
#   ③ 함수가 에러로 멈추면 '에러'로 세고 다음 조건으로 넘어가기
#   ④ 함수마다 맞음, 틀림, 에러의 수와 처음 틀린 조건 출력
#   ⑤ 함수마다 무엇을 잘못했는지 한 줄로 출력
#
# ■ 출력 예
#   조건 수: 60
#   search_a: {'맞음': 60, '틀림': 0, '에러': 0} / 처음 틀린 조건: 없음
#   search_b: {'맞음': 12, '틀림': 48, '에러': 0} / 처음 틀린 조건: 11-13까지, 전체, 안전모 미착용 → 52, 117 (정답 52)
#   search_c: {'맞음': 34, '틀림': 26, '에러': 0} / 처음 틀린 조건: 11-13까지, 전체, 전체 → 108, 108 (정답 117)
#   search_d: {'맞음': 43, '틀림': 0, '에러': 17} / 처음 틀린 조건: 11-13까지, A구역, 출입 미승인 → IndexError, - (정답 0)
#   search_b: 차트를 만들 때 유형 조건을 빠뜨렸다
#   search_c: 종료일의 0시까지만 포함해 종료일 기록이 빠졌다
#   search_d: 결과가 없는데 첫 줄(iloc[0])을 꺼내려고 했다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일

events = es.load_events("data/events.csv")
periods = [("2026-11-02", "2026-11-13"), ("2026-11-02", "2026-11-06")]
zones = [None] + sorted(events["구역"].unique())       # None은 전체
kinds = [None] + sorted(events["유형"].unique())

# 주어진 데이터 (조회 함수 네 개 : 목록 건수와 차트 합계를 돌려준다)
def search_a(start, end, zone, kind):
    part = es.filter_events(events, start, end, zone, kind)
    return len(part), es.count_by_hour(part)["건수"].sum()

def search_b(start, end, zone, kind):
    part = es.filter_events(events, start, end, zone, kind)
    return len(part), es.count_by_hour(es.filter_events(events, start, end, zone))["건수"].sum()

def search_c(start, end, zone, kind):
    part = es.filter_events(events, start, None, zone, kind)
    part = part[part["시각"] <= pd.Timestamp(end)]
    return len(part), es.count_by_hour(part)["건수"].sum()

def search_d(start, end, zone, kind):
    part = es.filter_events(events, start, end, zone, kind)
    top = es.count_by(part, "유형").iloc[0]             # 가장 많은 유형
    return len(part), es.count_by_hour(part)["건수"].sum()

# 여기에 코드를 작성하세요
