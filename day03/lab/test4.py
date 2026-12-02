# 목표: if-elif-else로 점수를 등급으로 분류하고 등급별 조치를 정한다

score = int(input("위험 점수: "))

# (1) 등급 분류 : 큰 기준부터 차례로

if score < 0:
    print("잘못된 점수입니다")
else:
    if score >= 90:
        grade = "매우위험"
    elif score >= 70:
        grade = "위험"
    elif score >= 50:
        grade = "주의"
    else:
        grade = "정상"
print(f"{score}점 → {grade}")

# # (2) 등급별 조치
# if grade == "매우위험":
#     action = "작업 중지, 현장 대피"
# elif grade == "위험":
#     action = "관리자 즉시 확인"
# elif grade == "주의":
#     action = "감시 강화"
# else:
#     action = "정상 운영"

# print(f"{score}점 → {grade} / {action}")
# # 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자

