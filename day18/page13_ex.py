import pandas as pd
import numpy as np
df=pd.DataFrame({'std_no':[1,2,3,4,5,6]
              ,'name':['a1','a2','a3','a4','a5','a6']
              ,'jumsu':[100,60,40,60,np.nan,75 ]})
print(df.index)
print(df.values)
# print(df)

# result=df.nlargest(3, columns='jumsu')
# print(result)


# result2=df.sort_values(by='jumsu', ascending=False).head(3)
# print(result2)