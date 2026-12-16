# ■ 문제  문자열 점수를 함수 체인으로 검사·보정·판정하고 등급별로 세어라.
# ■ 데이터  raw = ["85", " 42 ", "", "120", "-5", "63"]
# ■ 만들 함수 (앞 함수의 결과가 다음 함수의 입력)
#    ① parse_score(text) → 공백 제거 후 (정수, None), 빈 값이면 (None, "빈 값")
#    ② normalize(score) → 0 미만은 0, 100 초과는 100
#    ③ to_grade(score) → 70↑ 위험 / 50↑ 주의 / 정상
#    ④ process(text) → (점수, 등급, 오류)  ①~③을 차례로 부른다
#    ⑤ process_all(texts) → 한 건씩 출력하고 {등급: 개수} 반환
# ■ 출력 예 (일부)
#      '' → 오류: 빈 값
#      '120' → 100점 위험
#    등급별: {'위험': 2, '정상': 2, '주의': 1}
#
# [힌트] 막히면 하나씩 보세요
#   • 22번 check_score처럼 (값, 오류)를 함께 돌려준다
#   • 오류면 return None, None, err 로 바로 끝낸다
#   • process_all에서 오류면 출력하고 continue
#   • 등급별 개수는 카운터 패턴 d[k] = d.get(k, 0) + 1
#   • 함수마다 따로 불러 확인한 뒤 연결한다 (normalize(120) → 100?)


# 여기에 코드를 작성하세요
# int(값)
def parse_score(text):
    text = text.strip()
    if text == "":
        return None, "빈 값"
    return int(text), None

def normailize(score):
    if score < 0:
        return 0
    elif score > 100:
        return 100
    else:
        return score

def to_grade(score):
    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    else:
        return "정상"

def process(text):
    value, err = parse_score(text)   
    if err:
        return value, None, err
    score = normailize(value)
    return score, to_grade(score), err

def process_all(texts):
    counts = {}
    for text in texts:
        score, grade, err = process(text)
        if err:
            print(f"  '{text}' -> 오류: {err}")
            continue
        print(f"  '{text}' -> {score}점: {grade}")
        counts[grade] = counts.get(grade, 0) + 1
    return counts

raw = ["85", " 42 ", "", "120", "-5", "63"]
print("등급별", process_all(raw))