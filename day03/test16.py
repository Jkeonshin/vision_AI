name = input("작업자 이름:").strip()
helmet = input("안전모? (y/n): ").strip().lower() == "y"
zone = input("구역: ").strip()
high_zones = ["A동 옥상", "크레인 하부"]

if not name:
    print(" 존재하지 않는 사용자")
elif helmet:
    print(f" {name}님 안전모 착용")
elif zone in high_zones:
    print(f"{name}님 고위험 구역 진입")
else:
    print(f"{name} 안전모 미착용")