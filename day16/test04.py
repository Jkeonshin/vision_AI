from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
bad = df[df["시각"].isna()]                            # 바꾸지 못한 행
print("① 바꾸지 못한 기록:", len(bad), "건")
print(bad[["이벤트ID", "발생시각"]])

a=df['구역'].str.replace(" ", "")
df['구역']=a.str.upper()


before = df["구역"].nunique()
df["구역"] = df["구역"].str.replace(" ", "").str.upper()   # 빈칸 제거, 대문자
print("② 구역 종류:", before, "→", df["구역"].nunique())

target = df["유형"] == "안전모미착용"
df.loc[target, "유형"] = "안전모 미착용"               # 조건에 맞는 칸만
print("③ 고친 유형:", target.sum(), "건")

ok = df[df["시각"].notna()].copy()                     # 시각이 있는 행의 사본
hour = ok["시각"].dt.hour
ok["시간대"] = "야간"                                  # 먼저 모두 야간
ok.loc[(hour >= 6) & (hour < 18), "시간대"] = "주간"   # 낮 시간만 바꾼다
count = ok["시간대"].value_counts()
print("④ 주간", count["주간"], "/ 야간", count["야간"])
print("⑤ 합계 확인:", count.sum() == len(ok), count.sum())