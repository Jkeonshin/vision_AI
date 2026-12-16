# THREHOLD = 70

# def get_grade(score):
#     if score >= THREHOLD:
#         return "위험"
#     return "정상"


# # print("__name__", __name__)
# # print("안녕하세요")

# if __name__=="__main__":
#     print("안녕하세요")
#     print("safety_utils 자체테스트", get_grade(40))


THRESHOLD = 70

def calc_risk(base, violations, factor=1.0):
    return (base + violations * 10) * factor

def get_grade(score):
    if score >= 90:
        return "매우위험"
    elif score >= THRESHOLD:
        return "위험"
    elif score >= 50:
        return "주의"
    return "정상"

def format_line(name, score):
    return f"{name}: {score:.0f}점 ({get_grade(score)})"

if __name__ == "__main__":
    print("safety_utils 자체 테스트")
    print(get_grade(95), get_grade(75), get_grade(30))