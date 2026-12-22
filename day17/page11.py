from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).parent / "data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])


# a = df['시각'].dt.hour.value_counts()
# print(a)

hour = df. groupby(df["시각"]. dt. hour). size()
print ("나온 시간대:", hour.index.tolist())
print("12시가 있나:", 12 in hour.index)

full = hour.reindex(range(24), fill_value=0)

print("=======================")
print (full)
print ("가장많은 시간:", full. idxmax(), "M", full.max(), "건")

