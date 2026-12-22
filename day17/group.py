from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).parent / "data/events.csv",  # group.py가 있는 day17 폴더 기준으로 찾아요.
                 encoding="utf-8-sig", dtype={"작업자번호": str}, parse_dates=["시각"])
count = df.groupby("구역").size() # 구역이 같은 행끼리 묶어 개수 세기
print(count)
print("합계:", count.sum(), "/ 전체 행:", len(df))
ranked = count.sort_values(ascending=False) # 많은 순서로
print("가장 많은 구역:", ranked.index[0], ranked.iloc[0], "건")
