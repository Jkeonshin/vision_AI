from pathlib import Path
import pandas as pd                             # 판다스를 pd라고 부를게요. 아래의 pd.read_csv()가 판다스 기능이에요.

df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 번호를 문자로 읽으니 0055의 앞자리 0이 남아요 → 128행 7열
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # mixed로 날짜 형식을 각각 읽고, coerce로 확인중·11월 31일·빈칸은 NaT 처리 → 3건




print(df['시각'].isna())                        # 시각이 비었나요? 0번은 값이 있으니 False, 24번은 ‘확인중’이 NaT가 됐으니 True
print(df['시각'].notna())                       # 시각이 있나요? 0번은 null이 아니니 True, 24번은 NaT이니 False


data_null = (df["시각"].isna()).sum()           # isna()에서 True는 빈칸이에요. True만 1로 더하니 → 3
data_notnull = (df["시각"].notna().sum())       # notna()에서 True는 값이 있는 칸이에요. 128개 중 3개를 빼면 → 125

print(data_null)                                # 시각으로 바꾸지 못한 행은 24번, 102번, 109번이니 → 3
print(data_notnull)                             # 시각으로 바꿀 수 있었던 행만 세었으니 → 125

data=df[df['시각'].notna()]
print(data.head(2))

data2=df[df['시각'].isnull()]
print(data2)

data_null  = df['시각'].isna().count()          # count()는 False도 세요. True 3개와 False 125개를 합치면 → 128
data_notnull = df['시각'].notna().count()       # 판정이 반대여도 둘 다 값이죠. True 125개와 False 3개를 합치면 → 128

print(data_null)                                # data_null에 3 대신 방금 센 전체 판정 수가 저장됐으니 → 128
print(data_notnull)                             # data_notnull도 125 대신 전체 판정 수로 바뀌었으니 → 128




# df["날짜"] = df["시각"].dt.strftime("%m-%d")                            # 첫 기록은 11월 2일이죠. %m은 월, %d는 일이니 → "11-02"
# df["시"] = df["시각"].dt.hour                                           # 첫 기록 06:17:24에서 시만 꺼내니 → 6
# print(df[["이벤트ID", "시각", "날짜", "시"]].head(3))                   # 앞 세 행만 보면 E0001, E0002, E0003의 시는 차례로 → 6, 8, 8

# print("첫 기록:", df["시각"].min())                                     # NaT를 건너뛰고 가장 이른 시각을 찾으면 → 2026-11-02 06:17:24
# print("마지막 기록:", df["시각"].max())                                 # NaT를 건너뛰고 가장 늦은 시각을 찾으면 → 2026-11-13 21:28:25
# start, end = pd.Timestamp("2026-11-05"), pd.Timestamp("2026-11-06")     # 시간을 생략했으니 시작은 5일 0시, 끝은 6일 0시예요.
# day = df[(df["시각"] >= start) & (df["시각"] < end)]                    # 5일 0시는 포함하고 6일 0시는 빼니 5일 기록만 남아요 → 16행
# print("11월 5일:", len(day), "건")                                      # len(day)는 남은 행 수를 세니까 → 11월 5일: 16 건
