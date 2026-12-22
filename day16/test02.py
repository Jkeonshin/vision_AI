from pathlib import Path
import pandas as pd                             # 판다스를 pd라고 부를게요. 아래의 pd.read_csv()가 판다스 기능이에요.

df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv",
encoding="utf-8-sig", dtype={"작업자번호": str})

print(df['구역'].unique().tolist())
# ['A구역', 'C구역', 'B구역', '출입구', 'A구역 ', 'A 구역', nan, 'B구역 ', ' A구역', 'a구역', ' B구역']

print("정리 전", df['구역'].nunique(), "종류", df['구역'].unique().tolist())
data=df['구역'].str.replace()



# df["날짜"] = df["시각"].dt.strftime("%m-%d")                            # 첫 기록은 11월 2일이죠. %m은 월, %d는 일이니 → "11-02"
# df["시"] = df["시각"].dt.hour                                           # 첫 기록 06:17:24에서 시만 꺼내니 → 6
# print(df[["이벤트ID", "시각", "날짜", "시"]].head(3))                   # 앞 세 행만 보면 E0001, E0002, E0003의 시는 차례로 → 6, 8, 8

# print("첫 기록:", df["시각"].min())                                     # NaT를 건너뛰고 가장 이른 시각을 찾으면 → 2026-11-02 06:17:24
# print("마지막 기록:", df["시각"].max())                                 # NaT를 건너뛰고 가장 늦은 시각을 찾으면 → 2026-11-13 21:28:25
# start, end = pd.Timestamp("2026-11-05"), pd.Timestamp("2026-11-06")     # 시간을 생략했으니 시작은 5일 0시, 끝은 6일 0시예요.
# day = df[(df["시각"] >= start) & (df["시각"] < end)]                    # 5일 0시는 포함하고 6일 0시는 빼니 5일 기록만 남아요 → 16행
# print("11월 5일:", len(day), "건")                                      # len(day)는 남은 행 수를 세니까 → 11월 5일: 16 건
