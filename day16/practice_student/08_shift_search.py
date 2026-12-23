# 슬라이드 31. 종합 실습 - ③ 기간과 근무조로 조회하기 (학생용)
#
# ■ 문제  기간, 구역, 근무조를 골라 기록을 조회하고, 조건에 맞는 기록이 없으면 사유를 보여 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - pd.Timestamp, pd.Timedelta, dt.hour
#   - 기본값이 None인 매개변수, if문
#   - &, df.loc, sort_values, to_string
#
# ■ 할 일
#   ① 시각 변환, 구역 표기 통일, 중복 제거로 조회용 표 만들기
#   ② 근무조 열 추가 : 6~13시 '오전조', 14~21시 '오후조', 나머지 '야간조'
#   ③ search(start, end, zone=None, shift=None) : 종료일 하루 전체가 포함되게 조회
#   ④ 조건을 주지 않은 항목은 전체를 대상으로 하기
#   ⑤ 시작일이 종료일보다 늦거나 결과가 0건이면 사유 출력
#   ⑥ 주어진 조건 4가지로 시험
#
# ■ 출력 예
#   [2026-11-05 ~ 2026-11-05] 구역 A구역 / 근무조 전체
#     건수: 10
#   이벤트ID                  시각  구역      유형
#   E0045 2026-11-05 08:05:24 A구역 안전모 미착용
#   E0046 2026-11-05 09:08:25 A구역 안전모 미착용
#   E0047 2026-11-05 10:49:26 A구역 안전모 미착용
#   [2026-11-09 ~ 2026-11-13] 구역 전체 / 근무조 야간조
#     건수: 5
#   이벤트ID                  시각  구역      유형
#   E0082 2026-11-09 23:26:12 B구역 안전모 미착용
#   E0091 2026-11-10 22:55:48 출입구  출입 미승인
#   E0092 2026-11-11 01:03:20 C구역 안전모 미착용
#   [2026-11-07 ~ 2026-11-08] 구역 전체 / 근무조 전체
#     사유: 조건에 맞는 기록이 없습니다
#   [2026-11-10 ~ 2026-11-09] 구역 B구역 / 근무조 전체
#     사유: 시작일이 종료일보다 늦습니다
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 종료일 포함 : 시각 < 종료일 + pd.Timedelta(days=1)
#   • if zone is not None: 일 때만 조건 추가
#   • 근무조는 기본값을 야간조로 두고 loc로 바꾸기
#   • dt.hour는 0~23
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
queries = [("2026-11-05", "2026-11-05", "A구역", None),
           ("2026-11-09", "2026-11-13", None, "야간조"),
           ("2026-11-07", "2026-11-08", None, None),
           ("2026-11-10", "2026-11-09", "B구역", None)]

# 여기에 코드를 작성하세요
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")      # 시각 글자를 날짜와 시간으로 바꾼다. 잘못된 값은 NaT가 된다
df["구역"] = df["구역"].str.replace(" ", "").str.upper()                        # 구역의 공백을 지우고 영문을 대문자로 바꾼다. 예: a구역 → A구역
df = df.drop_duplicates(subset="이벤트ID", keep="first")                       # 같은 이벤트ID가 있으면 첫 기록만 남긴다

hour = df["시각"].dt.hour                                                     # 시각에서 시간만 꺼낸다. 예: 08:05:24 → 8
df["근무조"] = "야간조"                                                           # 근무조를 우선 모두 야간조로 넣는다
df.loc[(hour >= 6) & (hour < 14), "근무조"] = "오전조"                            # 6~13시는 오전조로 바꾼다. 예: 8시 → 오전조
df.loc[(hour >= 14) & (hour < 22), "근무조"] = "오후조"                           # 14~21시는 오후조로 바꾼다. 예: 15시 → 오후조


def search(start, end, zone=None, shift=None):                              # 기간과 구역, 근무조를 받아 기록을 찾는다
    zone_name = "전체" if zone is None else zone                              # 구역을 안 주면 전체로 표시한다. 예: None → 전체
    shift_name = "전체" if shift is None else shift                           # 근무조를 안 주면 전체로 표시한다. 예: None → 전체
    print(f"[{start} ~ {end}] 구역 {zone_name} / 근무조 {shift_name}")           # 조회 기간과 조건을 출력한다

    start_day = pd.Timestamp(start)                                         # 시작일 글자를 날짜로 바꾼다. 예: 2026-11-05 00:00:00
    end_day = pd.Timestamp(end)                                             # 종료일 글자를 날짜로 바꾼다
    if start_day > end_day:                                                 # 시작일이 종료일보다 늦은지 확인한다
        print("  사유: 시작일이 종료일보다 늦습니다")                                      # 날짜 순서가 잘못됐다고 알려 준다
        return                                                              # 함수를 여기서 끝낸다

    next_day = end_day + pd.Timedelta(days=1)                               # 종료일에 하루를 더한다. 예: 11-05 → 11-06 00:00:00
    condition = (df["시각"] >= start_day) & (df["시각"] < next_day)             # 시작일부터 종료일 밤까지 포함하는 조건을 만든다

    if zone is not None:                                                    # 구역을 골랐는지 확인한다
        condition = condition & (df["구역"] == zone)                          # 고른 구역만 남도록 조건을 더한다. 예: A구역
    if shift is not None:                                                   # 근무조를 골랐는지 확인한다
        condition = condition & (df["근무조"] == shift)                        # 고른 근무조만 남도록 조건을 더한다. 예: 야간조

    result = df.loc[condition, ["이벤트ID", "시각", "구역", "유형"]]                 # 조건에 맞는 기록에서 필요한 네 열을 꺼낸다
    if len(result) == 0:                                                    # 찾은 기록 수가 0인지 확인한다
        print("  사유: 조건에 맞는 기록이 없습니다")                                      # 조회 결과가 없는 이유를 출력한다
        return                                                              # 보여 줄 기록이 없으므로 함수를 끝낸다

    result = result.sort_values("시각")                                       # 시각이 빠른 기록부터 정렬한다
    print("  건수:", len(result))                                             # 전체 기록 수를 출력한다. 예: 첫 조회는 10건
    table = result.head(3).to_string(index=False)                           # 앞의 3건을 번호 없이 글자로 바꾼다
    header, rows = table.split("\n", 1)                                     # 첫 줄은 열 이름, 나머지는 기록으로 나눈다
    print(header)                                                           # 이벤트ID, 시각, 구역, 유형을 출력한다
    print(rows.replace("  ", " "))                                          # 기록의 연속 공백을 줄여 출력한다


for start, end, zone, shift in queries:                                     # 조회 조건 4개를 하나씩 꺼낸다
    search(start, end, zone, shift)                                         # 꺼낸 기간과 구역, 근무조로 조회한다
