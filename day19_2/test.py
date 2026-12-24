import pandas as pd


df=pd.DataFrame({'name':['a','test','b','haha','a','a','b']})
result=df['name'].unique()
print(result)
print('-------------')
sort_data=['전체']+sorted(result)
print(sort_data)