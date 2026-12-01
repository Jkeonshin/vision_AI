# input_to_number•py
age_text = input("나이: ")
print (age_text, type (age_text)) #str

# str int 변환 후 계산
age = int (age_text)
print (age + 5)   # 5년 후 

# 점수 2개 입력 후 평균
s1 = int(input ("1차: "))
s2= int(input("2차: "))
print(f"평균: {(s1+s2)/2}")
