
#잘못된 부문 =>  여기서는 문자열이라서 -> 1020이 나오는데 
age1 = input ("작업자 1 나이: ")
age2 = input ("작업자 2 나이: ")
print (f"DEBUG: age1={age1}, type={type(age1)}")
total = age1 + age2 
print(f"DEBUG: total={total}")


# 수정 int 로 변환 
age1 = int(input ("작업자 1: "))
age2 = int(input("작업자 2: "))
print (f"평균 : {(age1+age2)/2}")