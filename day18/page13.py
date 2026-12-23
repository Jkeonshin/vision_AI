from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "day17" / "data" / "events.csv"
df = pd.read_csv(DATA_PATH, encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
                 
hour = df.groupby(df["시각"].dt.hour).size()           # 시간대별 건수
full = hour.reindex(range(24), fill_value=0)           # 빠진 시간은 0
print("0건인 시간:", full[full == 0].index.tolist())
for h, n in full.nlargest(3).items():                  # 큰 값 3개
    print(f"{h}시: {n}건")

df["요일"] = df["시각"].dt.day_of_week                # 월 0 ~ 일 6
df["날짜"] = df["시각"].dt.normalize()                 # 그날 0시
week = df.groupby("요일").agg(건수=("이벤트ID", "count"), 날수=("날짜", "nunique"))
week["하루평균"] = week["건수"] / week["날수"]
names = ["월", "화", "수", "목", "금", "토", "일"]
for d, row in week.iterrows():                         # 한 줄씩 꺼내기
    print(f"{names[d]}요일: {row['건수']:.0f}건, {row['날수']:.0f}일, 하루 평균 {row['하루평균']:.1f}건")
print("정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.")
