# events_raws.csv파일을 가져와서 df에 담아줘
# 발생시각이 자료는 현재 결측도 있고 타입이 /와 
# 같이 사용되고 있어
# 그 상태에서 발생시각의 년도, 월, 시간의 컬럼을
# 각가 만들고 작업자번호 0044, 0055인 자료만 
# 추려서 월, 일, 시간, 작업유형을 추출해줘

from pathlib import Path                                          # 파일 위치를 기준으로 CSV를 찾으려고 Path를 가져와요.
import pandas as pd                                               # 판다스 이름을 pd로 줄였으니 pd.read_csv()로 읽을 수 있어요.

파일 = Path(__file__).resolve().parents[2] / "data" / "events_raw.csv"  # day17 → work → workspace로 올라가니 → workspace/data/events_raw.csv
df = pd.read_csv(파일, dtype={"작업자번호": str})                 # 작업자번호를 문자로 읽으니 0055가 55로 바뀌지 않아요 → 128행 7열

df["발생시각"] = pd.to_datetime(df["발생시각"], format="mixed", errors="coerce")  # 날짜마다 형식을 따로 읽으니 2026/11/02 08:57도 변환돼요 → 2026-11-02 08:57:00
df["년도"] = df["발생시각"].dt.year.astype("Int64")               # 첫 기록은 2026년이니 → 2026. Int64는 빈 날짜도 <NA>로 남겨 둬요.
df["월"] = df["발생시각"].dt.month.astype("Int64")                # 첫 기록 2026-11-02에서 월만 꺼내면 → 11
df["일"] = df["발생시각"].dt.day.astype("Int64")                  # 첫 기록의 02일을 정수로 바꾸면 앞의 0이 빠져요 → 2
df["시간"] = df["발생시각"].dt.hour.astype("Int64")               # 06:17:24에서 분과 초를 빼고 시만 꺼내니 → 6

조건 = df["작업자번호"].isin(["0044", "0055"])                    # 첫 행은 0055라 True, 다음 행은 0045라 False예요. True는 총 3개예요.
결과 = df.loc[조건, ["월", "일", "시간", "유형"]]                 # 쉼표 왼쪽은 True인 행, 오른쪽은 가져올 열이니 → 3행 4열
결과 = 결과.rename(columns={"유형": "작업유형"})                  # 열 이름만 바꾸니 → 월, 일, 시간, 작업유형
print(결과.to_string(index=False))                                # 행 번호를 숨기면 첫 줄의 데이터는 → 11  2  6  위험구역 침범
