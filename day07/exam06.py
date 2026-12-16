# (1) 기준값 기본 70
def is_dangerous(score, limit=70):
    return score >= limit

# (2) 보호구 기본값은 착용(True) : 안 쓴 것만 알려 준다
def check_ppe(helmet=True, vest=True, mask=True):
    missing = []
    if not helmet:
        missing.append("헬멧")
    if not vest:
        missing.append("조끼")
    if not mask:
        missing.append("마스크")
    return missing

# (3) 알림 : 기본 레벨 "주의"
def alert(message, level="주의"):
    print(f"[안전관제] {level}: {message}")

print(is_dangerous(75), is_dangerous(75, 80))
print(check_ppe(), check_ppe(vest=False))
alert("점검 시작")
alert("화재 감지", "위험")