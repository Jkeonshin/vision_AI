# 슬라이드 13. 실습 - 시간대별·요일별 집계 (학생용)
#
# ■ 문제  0건인 시간까지 포함한 시간대 표와 요일별 하루 평균을 만들어 이벤트가 몰리는 때를 찾는다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - dt.hour, dt.dayofweek, dt.normalize
#   - groupby, size, reindex(fill_value=0), nunique
#   - nlargest, iterrows, for문
#
# ■ 할 일
#   ① 0~23시 건수 표를 만들고 0건인 시간 목록 출력
#   ② 건수가 많은 시간 3개 출력
#   ③ 요일별 건수와 기록된 날짜 수를 구해 하루 평균 계산
#   ④ 월~금 순서로 한 줄씩 출력
#   ⑤ 0건인 시간을 '안전한 시간'이라고 말할 수 없는 이유 출력
#
# ■ 출력 예
#   0건인 시간: [0, 2, 3, 4, 5, 12, 18]
#   14시: 14건
#   11시: 11건
#   13시: 11건
#   월요일: 25건, 2일, 하루 평균 12.5건
#   화요일: 24건, 2일, 하루 평균 12.0건
#   수요일: 19건, 2일, 하루 평균 9.5건
#   목요일: 28건, 2일, 하루 평균 14.0건
#   금요일: 21건, 2일, 하루 평균 10.5건
#   정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])

# 여기에 코드를 작성하세요

df["시간"] = df["시각"].dt.hour
hourly = df.groupby("시간").size().reindex(range(24), fill_value=0)
print("0건인 시간:", list(hourly[hourly == 0].index))

for hour in hourly.nlargest(3).index:
    print(f"{hour}시: {hourly[hour]}건")

df["요일"] = df["시각"].dt.dayofweek
df["날짜"] = df["시각"].dt.normalize()
counts = df.groupby("요일").size()
days = df.groupby("요일")["날짜"].nunique()
average = counts / days

weekdays = ["월", "화", "수", "목", "금"]
for i in range(5):
    print(f"{weekdays[i]}요일: {counts[i]}건, {days[i]}일, 하루 평균 {average[i]:.1f}건")

print("정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.")

