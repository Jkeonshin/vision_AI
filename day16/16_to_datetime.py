from pathlib import Path
import pandas as pd
 
df=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig'
               , dtype={'작업자번호':str})

# info, describe, head, tail, sample, unique, nunique, loc, iloc 
# value_counts, sort_values , dtypes, columns, index

print(df['작업자번호'].value_counts())

# print(df.info())

#print(df['발생시각'].head())
 # 년도-월-일    년도/월/일 
one=pd.to_datetime(df['발생시각'], errors='coerce') 
mixed=pd.to_datetime(df['발생시각'], errors='coerce', format='mixed')
#print(one)
print(one.isna().sum())
print(mixed.isna().sum())

df['시각']=mixed


# print(df['시각'].dt.hour)
# print(df['시각'].dt.year)
# print(df['시각'].dt.month)


print(df['시각'].dt.strftime('%m-%d'))
