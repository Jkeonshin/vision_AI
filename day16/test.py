import pandas as pd                                         # 판다스를 pd로 줄여 부르니 아래에서 pd.DataFrame()으로 표를 만들 수 있어요.

df = pd.DataFrame({'name':['aa','ab','ctt','d']})           # name 열에 이름 4개를 넣었으니 → 4행 1열
print(df)                                                   # 아직 name 열만 있으니 소문자 그대로 → aa, ab, ctt, d
#   name
# 0   aa
# 1   ab
# 2  ctt
# 3    d

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선


a=df['name'].str.replace(' ','')                            # ' '는 공백 한 칸, ''는 빈 문자열이에요. 지울 공백이 없으니 → ['aa', 'ab', 'ctt', 'd']
df['new_name']=a.str.upper()                                # 소문자를 대문자로 바꿔 새 열에 넣어요. name은 그대로, new_name은 → ['AA', 'AB', 'CTT', 'D']
print(df)                                                   # 원래 이름과 대문자 이름을 나란히 출력해요 → 4행 2열, 첫 행은 aa와 AA
#   name new_name
# 0   aa       AA
# 1   ab       AB
# 2  ctt      CTT
# 3    d        D

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선

df['name']=a.str.upper()                                    # 기존 name 열에 다시 넣으니 소문자가 대문자로 바뀌어요 → AA, AB, CTT, D
print(df)                                                   # 두 열 모두 a를 대문자로 바꾼 값이니 첫 행은 → AA, AA
#   name new_name
# 0   AA       AA
# 1   AB       AB
# 2  CTT      CTT
# 3    D        D

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선

df['name']=df['name'].str.replace(' ','').str.upper()       # 공백이 없고 이미 대문자라서 두 작업을 다시 해도 → AA, AB, CTT, D
print(df)                                                   # name만 다시 처리했지만 값이 같으니 두 열 모두 그대로예요 → 4행 2열
#   name new_name
# 0   AA       AA
# 1   AB       AB
# 2  CTT      CTT
# 3    D        D



df = pd.DataFrame({'name':['aa','ab','ctt','d']})           # df에 새 표를 넣었으니 new_name은 없고 소문자 name만 있어요 → 4행 1열
print(df)                                                   # 새로 만든 표를 출력하니 → aa, ab, ctt, d
#   name
# 0   aa
# 1   ab
# 2  ctt
# 3    d

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선
print("-"*100)                                              # 문자열을 100번 반복하니 → - 기호 100개

df['name']=df['name'].str.replace(' ','').str.upper()       # 지울 공백은 없어요. upper()로 대문자로 바꿔 name에 저장해요 → AA, AB, CTT, D
print(df)                                                   # name에 덮어썼으니 열은 하나이고 값은 대문자예요 → AA, AB, CTT, D
#   name
# 0   AA
# 1   AB
# 2  CTT
# 3    D

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선

df = pd.DataFrame({'name':['   aa','a b','c tt','d   b']})  # 첫 값 앞에는 공백 3칸, 나머지 값 중간에는 각각 1칸, 1칸, 3칸이 있어요.
print(df)                                                   # 아직 공백을 지우지 않았으니 'a b'와 'd   b'도 띄어 쓴 그대로 나와요.
#     name
# 0     aa
# 1    a b
# 2   c tt
# 3  d   b

print("="*100)                                              # 문자열을 100번 반복하니 → = 기호 100개로 된 구분선



  

#notna() - 널값이 아닌애들  출력예시 -> 



