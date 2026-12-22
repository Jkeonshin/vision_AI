from pathlib import Path
import pandas as pd

print(pd.__version__)
wrong=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig')
right=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig'
                  , dtype={'작업자번호':str})
#print(wrong.info())

#print(wrong['작업자번호'])

# print(right.info())
# print(right['작업자번호'])

"""
산술연산   +  - * / ....
비교연산   >  >=  <  <=   == !=
논리연산   &(and)   | (or)
 & : 모든 조건이 True => True
 |  : 모든 조건이 False 일때 False
      => 여러개중에 한개라도 True=> True
"""
#print(right['작업자번호']==)

# print(wrong['작업자번호'].head(3))
# print('--------------------')
# print(right['작업자번호'].head(3))

# 작업자 번호가 0055인 자료를 출력하시오

# data=right[right['작업자번호']=='0055']
# print(data)


# 0025, 0026, 0040,   0008
#중복제거 
#print(right['작업자번호'].unique().tolist())


#Q  right 작업자 번호가 0025거나 0040인 자료의 
# 이벤트ID와 발생시각, 구역, 작업자번호를 출력하시오 12분까지 

# cond1=(right['작업자번호']=='0025')
# cond2=(right['작업자번호']=='0040')
# result=right[cond1| cond2][['이벤트ID','발생시각','구역','작업자번호']]
# print(result)

# right 작업자번호가 0025거나 0040인 자료의 갯수는?

# result= (cond1 | cond2).sum()
# print('자료갯수',result)

# result2=len(right[cond1| cond2])
# print(result2)


# true=> 1  false=>0
# true, false,  true, false 


# 작업자번호가 0025인 자료의 갯수

#print((right['작업자번호']=='0025').sum())

# True=> 1, False =>0


# 작업자번호가 0025인 자료 
# data=right[right['작업자번호']=='0025']
# print(data)

# print(len(data))

#구역 자료의 갯수 

#print(right['구역'].head(10))

# A구역, B구역 C구역 출입구 .... 

# print(right['구역'].unique().tolist())

# print(right['구역'].nunique())

# area_values=right['구역'].unique().tolist()
# for item in area_values:
#    data_count=(right['구역']==item).sum()
#    print(item, data_count)


# print('-----------------------')

# print(right['구역'].value_counts())

# print('-----------------')
# print(right['작업자번호'].isna()) # null이면 true, null이 아니면 false
# print(right['작업자번호'].isnull())

# print(right.isna().sum()) # 각 컬럼별 결측치 수 


# print(right.isna().sum())

# print(right['구역'].isna().sum())


#print(right['신뢰도'].dtypes)

score=pd.to_numeric(right['신뢰도'],errors='coerce')


print(right['구역'].unique().tolist())