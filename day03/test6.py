# 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

#==============================================================================

# y를 입력하면 True, 그 외는 False
h = input("헬멧? (y/n): ").lower() == "y"
v = input("조끼? (y/n): ").lower() == "y"
m = input("마스크? (y/n): ").lower() == "y"

# (1) 모두 착용
#if ____:
if h and v and m:
    print("✓ 모든 PPE 착용 - 진입 허용")
# (2) 하나라도 미착용
#elif ____:
elif not h or not v or not m:
    print("✗ 미착용 항목 있음 - 진입 차단")
    
#==============================================================================
# (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
count = h + v + m
print(f"착용 {count}/3")
if count == 0:
    print("PPE 전혀 없음")