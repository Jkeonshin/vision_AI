import pandas as pd
import numpy as np 

df=pd.DataFrame({
   'dept':['A','B','A','A','B','A','A']
   ,'name':['hong','kim','lee','park','kim',np.nan, np.nan]
   ,'age':[10,20, 10 ,20, 10, 50, np.nan]
   ,'addr':['서울','서울','광양','포항','경기',np.nan,'경기']
})
print(df)

max_data= df['age'].max()
idx_data= df['age'].idxmax()

print(max_data, idx_data)
#df.grouby('dept')[''].max()



# df = pd.read_csv(Path(__file__).parent / "data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])

# # result = 'a' in ['t1', 't2', 't3']
# # print(result)

# result='t1' in ['tl','t2','t3']
# print (result)
# t=range (0,10, 1)
# print (t)

# for item in range(10):
#    print(item, end='  ')


 
# print("전체 행:", len(df))
# print("기본 합계:", normal.sum())
# print("빈칸 포함 합계:", full.sum())
# print(full)







# from pathlib import Path
# import pandas as pd

# df=pd.DataFrame({
#    'dept':['A','B','A','A','B']
#    ,'name':['hong','kim','lee','park','kim']
#    ,'age':[10,20, 10 ,20, 10]
#    ,'addr':['서울','서울','광양','포항','경기']
# })


# data=df.groupby(by='dept')[['name','age','addr']].count()
# print(data)


# import pandas as pd
 
# df = pd.read_csv(Path(__file__).parent / "data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# pair = df.groupby(["구역", "유형"]).size()       # 구역과 유형의 조합마다
# # table = pair.reset_index(name="건수")            # 표로 바꾸고 열 이름 붙이기
# # print(table)

# # data=pair.reset_index()
# # print(data)

# data= df.groupby(by='dept').size()
# print(data)





# df = pd.read_csv(Path(__file__).parent / "data/events.csv",  # test.py가 있는 폴더 기준으로 CSV를 찾아요.
#                  encoding="utf-8-sig", dtype={"작업자번호": str}, parse_dates=["시각"])
# table = df.groupby("구역").agg(                  # 새 열 이름 = (원래 열, 계산)
#     건수=("이벤트ID", "count"),
#     신뢰도_있음=("신뢰도", "count"),
#     평균_신뢰도=("신뢰도", "mean"),
#     마지막_발생=("시각", "max"),
# )
# print(table)

# table["평균_신뢰도"] = table["평균_신뢰도"].round(2)

# table = table.reset_index()                      # 구역을 이름표에서 열로
# # print(table.to_string(index=False))

# print(table.to_string(index=False)) 



# # 주소별 나이의 평균, 합계 , 최대값 , 최소값 , 개수 

# result=df.groupby(by='addr')['age'].agg(['mean','sum','max','min'])
# print(result)

# # 평균: 나이, 급여는 합계로 급여 최대값 급여 최소값 
# result=df.groupby(by='addr').agg(나이평균=('age','mean')
#                          ,나이최대값 =('age','max')
#                          ,나이최소값 =('age','min'))
# print(result)





# # df.groupby(by='dept')['age'].mean()  # df전체에서 부서별평균을 내는데 나이에대한 평균을 낸다 

# # # 주소별 나이의 합계 
# # df.groupby(by='addr')[['age','kor','eng']].sum()


# # 부서별, 주소별 나이의 평균 
# result=df.groupby(by=['dept','addr'])['age'].mean() 
# print(result)


# # print(df)부서별 나이의 평균

# # #   dept  name  age addr
# # # 0    A  hong   10   서울
# # # 1    B   kim   20   서울
# # # 2    A   lee   10   광양
# # # 3    A  park   20   포항
# # # 4    B   kim   10   경기

# # result=df.groupby(by=['dept'])['age'].mean()   # mean -> 평균
# # print(result)

# # # A    13.333333
# # # B    15.000000
# # # Name: age, dtype: float64

# # result=df.groupby(by='dept')['age'].sum()
# # print(result)

# # # Name: age, dtype: float64
# # # dept
# # # A    40
# # # B    30
# # # Name: age, dtype: int64

# # result=df.groupby(by=['dept'])['age'].count()
# # print(result)

# # # Name: age, dtype: float64
# # # dept
# # # A    3
# # # B    2
# # # Name: age, dtype: int64

# # print("--------------------------------")
# # result=df.groupby(by='dept')['age'].count()
# # print(result)

# # # dept
# # # A    3
# # # B    2
# # # Name: age, dtype: int64

# # print("--------------------------------")

# # sort_data=result.sort_values(ascending=True)
# # print(sort_data)


# # print("--------------------------------")

