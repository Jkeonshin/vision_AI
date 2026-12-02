# # 목표: 작업자 정보 입력을 받아 출입 허가/거부를 종합 판정한다


# # access_judge.py
# name= input("이름: ").strip()
# has_id= input("출입증? ")=="y"
# hour = int(input ("시각: "))


# allowed= ["김안전", "이작업", "박관리"]
# denial = ""
# if name not in allowed: denial = "미등록"
# elif not has_id: denial = "출입증 없음"
# elif not (6 <= hour < 22): denial = "야간"

# print ("출입불가" + denial if denial else "허가")


allowed= ["김안전", "이작업", "박관리"]

name= input("이름: ").strip()
has_id = input("출입증? (y/n): ")
hour = int(input ("시각: "))

denial = ""
if name not in allowed: 
    denial = "미등록"
elif has_id == 'n':
    denial = "출입증 없음"
elif not (6 <= hour < 22):
    denial = "출입불가"

if denial:
    print(f"출입불가{denial}")
else:
    print("허가")

