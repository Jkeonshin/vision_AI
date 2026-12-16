# (1) 제목을 = 로 감싼 헤더
def print_header(title):
    print("=" * 40)
    print(title)
    print("=" * 40)

# (2) 레벨별 아이콘 알림 : 위험 🚨 / 주의 ⚠️ / 그 외 ℹ️
def print_alert(level, message):
    if level == "위험":
        icon = "🚨"
    elif level == "주의":
        icon = "⚠️"
    else:
        icon = "ℹ️"
    print(f"{icon} [{level}] {message}")

# (3) 작업자 카드
def print_worker_card(name, wid, score):
    print("+" + "-" * 28 + "+")
    print(f"  {name} ({wid})")
    print(f"  안전 점수: {score}점")
    print("+" + "-" * 28 + "+")

print_header("일일 안전 점검")
print_alert("위험", "PPE 미착용 감지 - CAM03")
print_alert("정보", "점검 완료")
print_worker_card("김안전", "12345", 78)