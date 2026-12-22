from pathlib import Path
import pandas as pd

df=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig'
            , dtype={'작업자번호':str})


#print(df.head(3))

#print(df.loc[[0,1,2]])
print(df.loc[0:3, ['이벤트ID','발생시각','구역']]) 

print('-------------------')

print(df.iloc[0:3, [0,1,2]])

print('--------------------')


print(df.head(3)[['이벤트ID','발생시각']])
print(df.iloc[:3][['이벤트ID','발생시각']])


"""
 인덱스가 0~10인 자료를 추출하시오 
 이벤트 ID, 구역,발생시각 

 loc, iloc  42분까지 


"""

# print(df.index) # 0 이름 
# r1=df.loc[:10 ,['이벤트ID','구역','발생시각']]
# print(r1)
# print('----------------')

# print(df.columns.tolist())
# #['이벤트ID', '발생시각', '구역', '유형', '작업자번호', '신뢰도', '사진']

# r2=df.iloc[0:11,[0,2,1]]
# print(r2)
# print('------------------')


# r3=df.iloc[:11][['이벤트ID','구역','발생시각']]
# print(r3)


# 구역이 A구역인 자료의 이벤트ID, 구역, 발생시각을 추출하시오 
r=df[df['구역']=='A구역'][['이벤트ID','구역','발생시각'] ]

print(r)

print('--------------------')
r2=df.loc[df['구역']=='A구역', ['이벤트ID','구역','발생시각']]
print(r2)