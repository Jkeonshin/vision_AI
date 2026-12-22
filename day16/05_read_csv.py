from pathlib import Path
import pandas as pd 


df=pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding='utf-8-sig')

#print(df)
#print(df.shape)

#col, row=  df.shape

# t1, t2, t3=('a','b','c') #unpacking
# print(t1)
# print(t2)
# print(t3)

#a=10,20 # packing

#print(a, type(a))


#print(df.info())

# print(df.columns)
# print(df.columns.tolist())
# print(list(df.columns))




# print(df.head(3))

# print('--------')

# print(df.tail()) # default:5   tail(n): n개 만큼 

# print('------')
# print(df.sample(3))



#print(df.index)


# print(type(df))
# print(type(df['구역']))k


#print(df.columns.tolist())

#print(df.head())

#print(df[['이벤트ID','발생시각','유형']].head(2))

#print(type(df['구역'] ),  df['구역'].shape)
#print(type(df[['이벤트ID','구역']] ),  df[['이벤트ID','구역']].shape)

# print(df['이벤트ID'].head(3))
# print('-----------------')
# print(df['이벤트ID'][:3])


#print(df.info())
#print(df['작업자번호'].tolist())

# print(df['신뢰도'].dtypes)
#print(df['신뢰도'])

# score=pd.to_numeric(df['신뢰도'], errors='coerce')
# print(score)


#print(help(pd.to_numeric))


#print(df.describe())


# data=10 #숫자
# data2='10' #숫자형 문자 
# #print(data+'aaa')
# print(data2+'aaa')

 # 15분까지 
# 신뢰도  숫자로 바꾸고 
# 평균하고 중앙값을 출력하고  (mean, median)
# describe를 이용하여 전체 파악

#check_data=df['신뢰도'].dtypes
#print(check_data)

score=pd.to_numeric(df['신뢰도'], errors='coerce')
print(score)

mean_data=score.mean()
max_data=score.max()
min_data=score.min()
median_data=score.median()

print(mean_data.round(2), max_data.round(2)
       , min_data.round(2), median_data.round(2))

print(score.describe().round(2))


#IQR : Q3- Q1
# 이상치  z-score, IQR
# lower : Q1-1.5*IQR
# uppper:  Q3+ 1.5*IQR

import numpy as np

q1= score.quantile(0.25)
q2=score.quantile(0.5)
q3=score.quantile(0.75)

IQR= q3-q1
print(q1, q2, q3)

lower=q1- 1.5*IQR
upper=q3+1.5*IQR

print(lower, upper)


print('=====  작업자 번호 =====')

print(df['작업자번호'].head(10))