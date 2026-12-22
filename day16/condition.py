from pathlib import Path
import pandas as pd 
PATH = Path(__file__).resolve().parent / "data/events_raw.csv"

df = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})

# 구역이 B구역이거나 C구역인  자료의 
# 이벤트ID, 구역, 유형을 출력하시오

# cond1=df['구역']=='B구역'
# cond2 =df['구역']=='C구역'
# column_names=['이벤트ID','구역','유형']
# result=df[cond1 | cond2][column_names]
# print(result.head(2))
# print('-------------------------')

# #(df['구역']=='A구역' )| (df['구역']=='B구역') | (df['구역']=='C구역')

# result=df['구역'].isin(['B구역','C구역'])

# print(df[result].head(2))

# print('===========================')

#['이벤트ID', '발생시각', '구역', '유형', '작업자번호', '신뢰도', '사진']
# 구역이 B구역이고 유형이 안전모 미착용인 자료를 출력하시오 
#print(df.columns.tolist())

# cond1=(df['구역']=='B구역')
# cond2=(df['유형']=='안전모 미착용')

# result=df[cond1 & cond2]
# print(result.head(2))


print(df)