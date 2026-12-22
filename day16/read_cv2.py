from pathlib import Path
import pandas as pd

print(pd.__version__)
wrong=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig')
right=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig'
                  , dtype={'작업자번호':str})
#print(wrong.info())
#print(wrong['작업자번호'])
print(right.info())
print(right['작업자번호'])







