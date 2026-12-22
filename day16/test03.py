import pandas as pd
df=pd.DataFrame({'name':['aaa','ab','ctt','d']})

#print(df)
data=df['name'].replace('a','hello')
print(data)

# #0    aaa
# 1     ab
# 2    ctt
# 3      d
# Name: name, dtype: str

data=df['name'].str.replace('a','hello')
print(data)
# Name: name, dtype: str
# 0    hellohellohello
# 1             hellob
# 2                ctt
# 3                  d
# Name: name, dtype: str

data2=df['name'].str.upper() # str -> 소문자자료를 모두 대문자로 변환 
print(data2)
# Name: name, dtype: str
# 0    HELLOHELLOHELLO
# 1             HELLOB
# 2                CTT
# 3                  D
# Name: name, dtype: str

data3=df['name'].str.lower() # str -> 대문자자료를 모두 소문자로 변환 
print(data3)
# Name: name, dtype: str
# 0    hellohellohello
# 1             hellob
# 2                ctt
# 3                  d
# Name: name, dtype: str


dtype={'작업자번호':str}
