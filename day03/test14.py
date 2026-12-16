allowed = ["김안전", "이작업", "박관리"]

# 1. 작업자 정보 입력
name = input("작업자 이름: ").strip()
hour = int(input("출입 시각 (0~23시): "))
has_id_card = input("출입증이 있나요? (y/n): ") == "y"
helmet = input("안전모를 착용했나요? (y/n): ") == "y"
vest = input("안전조끼를 착용했나요? (y/n): ") == "y"
risk_score = int(input("위험 점수 (0~100): "))

# 2. 위에서부터 차례로 검사해 첫 번째 거부 사유 기록
denial = None

if name not in allowed:
    denial = "미등록"
elif not (6 <= hour < 22):
    denial = "야간 금지"
elif not has_id_card:
    denial = "출입증"
elif not (helmet and vest):
    denial = "PPE"
elif risk_score >= 80:
    denial = "고위험"

# 3. 최종 결과 출력
if denial is None:
    print(f"{name}님 출입 허용")
else:
    print(f"{name}님 출입 거부: {denial}")