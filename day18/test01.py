# merge, concat

import pandas as pd

df1 = pd.DataFrame({
    "사원": [1, 2],
    "이름": ["홍길동", "김철수"]
})

df2 = pd.DataFrame({
    "사원": [3, 4],
    "이름": ["김하나", "김지연"]
})

total = pd.concat([df1, df2])
print(total)


print('==============================================')
df3=pd.DataFrame({'사원':[1,2,3,4],
                  '이름':['홍길동','김철수','김하나','김지연']})
df4=pd.DataFrame({'사원':[1,3,2,7]
                  ,'급여':[300,400,500,7000]})

#result = pd.merge(df3, df4, on='사원', how='inner') #how에는 -> inner, outer, left, right 4가지 옵션이 있음

result = pd.merge(df3, df4, on='사원', how='outer') 

print(result)





# df3 = pd.DataFrame({
#     "사원": [1, 3, 2, 7],
#     "급여": [300, 400, 500, 7000]
# })



# print("df1")
# print(df1)

# print("df2")
# print(df2)

# print("df3")
# print(df3)
