
allowed= ["김안전","이작업","박관리"]

name = input("이름: ").strip()
hour = int(input("시간 (0~23): "))
has_id_card = input("출입증? (y/n): ") == "y"
helmet = input("안전모? (y/n): ") == "y"
vest = input("안전조끼? (y/n): ") == "y"
risk_score = int(input("위험 점수 : "))

denial = None
if not name:
    denial = "이름없음"
elif name not in allowed:
    denial = "미등록"
elif not (6 <= hour < 22):
    denial = "야간 금지"
elif not has_id_card: #False ?
    denial = "출입증없음"
elif not (helmet and vest):
    denial = "PPE미착용"
elif risk_score >= 80:
    denial = f"고위험 구역{risk_score}점수"

if denial is None:
    print("출입허가")
else:
    print(f"출입거부-{denial}")