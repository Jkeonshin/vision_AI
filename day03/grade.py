grade = input("등급 (A/B/C/D/F): ").upper()

match grade:
    case "A" | "B":
        print("우수",  "성공입니다.")
    case "C":
        print("보통",  "보통입니다")
    case "D" | "F":
        print("개선 필요", "실패입니다")
    case _:
        print("미정", "미정입니다")

