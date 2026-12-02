# grade = input("등급 (A/B/C/D/F): ").upper()

# match grade:
#     case "A" | "B":
#         print("우수",  "성공입니다.")
#     case "C":
#         print("보통",  "보통입니다")
#     case "D" | "F":
#         print("개선 필요", "실패입니다")
#     case _:
#         print("미정", "미정입니다")

event = input("이벤트 (위험감지/PPE미착용/출입증없음/정상): ").strip()
match event:
    case "위험감지":
        print("관제실 알림")
    case "PPE미착용":
        print("관리자 호출")
    case "출입증없음":
        print("출입 금지")
    case _:
        print("미정", "미정입니다")

