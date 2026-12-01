# STEP 1. 작업자 상태 입력
helmet = input("안전모 착용 (y/n): ") == "y"
gloves = input("장갑 착용 (y/n): ") == "y"
shoes = input("안전화 착용 (y/n): ") == "y"
score = int(input("위험 점수 (0~100): "))
hour = int(input("현재 시각 (0~23시, 정수): "))

# STEP 2. 조건을 하나씩 판단
all_ppe = helmet and gloves and shoes
any_off = (not helmet) or (not gloves) or (not shoes)
score_ok = 0 <= score < 70
time_ok = 9 <= hour < 18

can_work = all_ppe and score_ok and time_ok

print("보호구 모두 착용:", all_ppe)
print("미착용 보호구 있음:", any_off)
print("위험 점수 통과:", score_ok)
print("작업 시간 안:", time_ok)
print("작업 가능:", can_work)