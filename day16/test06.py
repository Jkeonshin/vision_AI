import pandas as pd
import numpy as np

df=pd.DataFrame({'name':['hong', np.nan, 'park',np.nan,'hong']
           ,'age':[100,np.nan, 20, np.nan, 80]
   })


print(df)
#    name    age
# 0  hong  100.0
# 1   NaN    NaN
# 2  park   20.0
# 3   NaN    NaN
# 4  hong   80.0


#fillna() - 널값을 채워줘
df['new_name']=df['name'].fillna('test')
print(df)
#    name    age new_name
# 0  hong  100.0     hong
# 1   NaN    NaN     test
# 2  park   20.0     park
# 3   NaN    NaN     test
# 4  hong   80.0     hong


print("-"*100)

df=pd.DataFrame({'name':[np.nan, np.nan, 'park',np.nan,'hong']
           ,'age':[100,np.nan, np.nan, np.nan, 80]
   })
print(df)
#    name    age
# 0   NaN  100.0
# 1   NaN    NaN
# 2  park    NaN
# 3   NaN    NaN
# 4  hong   80.0
print("-"*100)

test =df.dropna()
print(test)
#    name   age
# 4  hong  80.0

print("----------------------------------------------------------------------------------------------------")

df.dropna(subset=['name'])
print(df)
#    name    age
# 0   NaN  100.0
# 1   NaN    NaN
# 2  park    NaN
# 3   NaN    NaN
# 4  hong   80.0

print("----------------------------------------------------------------------------------------------------")


print(test)





