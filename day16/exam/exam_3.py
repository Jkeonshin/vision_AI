# 시각 변환과 표기 통일
# 목표: 모양이 섞인 시각과 흔들린 표기를 통일하고, 바꾸지 못한 기록은 따로 확인한다
# 문제
# value_counts
# 118₴ 7 pd.to_datetime(errors»'coerce", format»'mixed) - str.replace, str.upper, dt.hour - df.loc|2521, 2l) - l, isna, value_counts
# ① 시각 열을 새로 만들고 바꾸지 못한 기록의 이번드I0와 원래 값 출력
# ② 구역의 빈칸을 지우고 대문자로 동일한 뒤 정리 전후 종류 수 줄력
# ③ '안전모미착용'을 '안전모 미착용'으로 고치고 고친 건수 출력
# ④ 시각이 있는 기록에 시간대 열 추가: 6시 이상 18시 미만은 주간, 나머지는 야간'
# ⑤ 주간. 야간 건수를 출력하고 합이 시각이 있는 행 수와 같은지 확인
# 확인: 시각을 바꾸지 못한 기록 3건, 구역 10종류 > 4종류, 주간 +야간 =125

from pathlib import Path  # 실행 위치와 관계없이 원본 CSV 경로를 찾는다.

import pandas as pd  # CSV를 읽고 표의 데이터를 정리한다.

csv_path = Path(__file__).resolve().parents[3] / "data" / "events_raw.csv"  # workspace의 공용 CSV를 찾는다.
df = pd.read_csv(csv_path, encoding="utf-8-sig", dtype={"작업자번호": str})  # 작업자번호의 앞자리 0을 보존한다.

# ① 변환 결과를 새 열에 넣고, 실패한 기록의 원본 값을 확인한다.
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 여러 형식을 변환하고 실패하면 NaT를 넣는다.
failed = df["시각"].isna()  # 변환 후 시각이 비어 있는 행을 표시한다.
print("바꾸지 못한 기록:", failed.sum(), "건")  # 변환에 실패한 행 수를 출력한다.
print(df.loc[failed, ["이벤트ID", "발생시각"]])  # 실패한 행의 이벤트ID와 원래 시각을 출력한다.

# ② 구역 이름에서 공백을 지우고 대문자로 통일한다.
before = len(df["구역"].value_counts())  # 정리 전 구역 종류 수를 센다.
df["구역"] = df["구역"].str.replace(r"\s+", "", regex=True).str.upper()  # 구역 이름의 공백을 없애고 대문자로 바꾼다.
after = len(df["구역"].value_counts())  # 정리 후 구역 종류 수를 센다.
print("구역 종류:", before, "→", after)  # 정리 전후 종류 수를 출력한다.

# ③ 띄어쓰기가 빠진 유형만 고친다.
target = df["유형"] == "안전모미착용"  # 고쳐야 할 행을 표시한다.
df.loc[target, "유형"] = "안전모 미착용"  # 표시한 행의 유형만 수정한다.
print("고친 유형:", target.sum(), "건")  # 수정한 행 수를 출력한다.

# ④ 유효한 시각을 주간과 야간으로 나눈다.
valid = ~failed  # 변환에 성공한 행을 표시한다.
hour = df["시각"].dt.hour  # 변환한 시각에서 시를 꺼낸다.
daytime = (hour >= 6) & (hour < 18)  # 06시 이상 18시 미만을 주간으로 표시한다.
df["시간대"] = pd.NA  # 시각이 없는 행은 시간대를 빈 값으로 둔다.
df.loc[valid & daytime, "시간대"] = "주간"  # 유효한 시각 중 주간에 해당하는 행에 입력한다.
df.loc[valid & ~daytime, "시간대"] = "야간"  # 유효한 시각 중 나머지 행에 입력한다.

# ⑤ 주간·야간 건수의 합이 유효 시각의 건수와 같은지 확인한다.
counts = df["시간대"].value_counts()  # 빈 값을 제외하고 시간대별 건수를 센다.
day_count = counts.get("주간", 0)  # 주간 기록이 없으면 0건으로 읽는다.
night_count = counts.get("야간", 0)  # 야간 기록이 없으면 0건으로 읽는다.
total = day_count + night_count  # 주간과 야간 건수를 더한다.
print(f"주간 {day_count} / 야간 {night_count}")  # 시간대별 건수를 출력한다.
print("합계 확인:", total == valid.sum(), total)  # 시간대 합계와 유효 시각 건수가 일치하는지 출력한다.

# 실행 결과
# 바꾸지 못한 기록: 3 건
#      이벤트ID                 발생시각
# 24   E0024                  확인중
# 102  E0097  2026-11-31 21:10:00
# 109  E0104                  NaN
# 구역 종류: 10 → 4
# 고친 유형: 5 건
# 주간 96 / 야간 29
# 합계 확인: True 125
