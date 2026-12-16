# (1) 숫자 반환
def add_risk(base, violations):
    result = base + violations * 10
    return result

# (2) 문자열 반환 : 90 매우위험 / 70 위험 / 50 주의 / 30 관심 / 정상
def get_grade(score):
    if score >= 90:
        return "매우위험"
    elif score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    elif score >= 30:
        return "관심"
    return "정상"

# (3) True/False 반환
def is_dangerous(score):
    return score >= 70

# (4) 함수 결과를 다른 함수에 넘기기
total = add_risk(40, 3)
grade = get_grade(total)
print(f"점수 {total} → {grade}, 위험? {is_dangerous(total)}")
print(f"점수 25 → {get_grade(25)}, 위험? {is_dangerous(25)}")