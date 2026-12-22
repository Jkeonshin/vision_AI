import pandas as pd 

df=pd.DataFrame(data=[[1,'hong',10],
              [2, 'park',25]
              ,[4, 'park',20]
              ,[3, 'kim',20]
              ,[5, 'kim',20]
              ,[6, 'lee',20]]
              , index=['a1','a2','a3','a4','a5','a6'] 
              , columns=['no','name','age'])


#print(df)             

#df.loc['a4','name']

# print('-------')

# print(df)
# df.loc['a4','name']='kang'

# print(df)



#20점 점수를 100점으로 바꾸시오.  
df.loc[df['age']==20,'age']=100
print(df)

# result=df.loc[df['age']==20,'age']
# print(result)

# print(df)

#print(df[['name','age']])  # name, age 

#print(df.loc['a1'])


# data=df.loc[['a1','a3','a4']]
# print(data)

# data=df.loc[ ['a1','a3','a4'], ['name','age']]
# print(data)

# result=df.iloc[0:2]
# print(result)