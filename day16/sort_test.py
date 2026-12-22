import pandas as pd 


df=pd.DataFrame({'name':['a1','a2','a3','a4']
                 ,'kor':[90,100,80,85]
                 ,'eng':[100,100,80,90]
                 })

#print(df)                

sort_df=df.sort_values(by=['eng','kor'], ascending=[True, True]) #내림차 정렬 

print(sort_df)