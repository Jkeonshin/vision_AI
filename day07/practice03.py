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


raw = ["85", " 42 ", "", "120", "-5", "63"]


def parse_score(text):                          # ① 입력 문자열을 검사합니다.
    text = text.strip()                         # 양쪽 공백을 지웁니다.
    if text == "":                              # 공백만 있던 입력도 빈 값입니다.
        return None, "빈 값"                    # 점수 대신 오류를 전달합니다.
    try:
        return int(text), None                  # 정수로 바꾸면 오류는 없습니다.
    except ValueError:
        return None, "정수가 아님"               # 변환할 수 없는 입력도 따로 처리합니다.


def normalize(score):                           # ② 점수를 0~100 범위로 조정합니다.
    if score < 0:
        return 0                                # 음수는 0점으로 바꿉니다.
    if score > 100:
        return 100                              # 100점 초과는 100점으로 바꿉니다.
    return score                                # 범위 안의 값은 그대로 돌려줍니다.


def to_grade(score):                            # ③ 높은 기준부터 등급을 판정합니다.
    if score >= 70:
        return "위험"                           # 70점 이상
    if score >= 50:
        return "주의"                           # 50~69점
    return "정상"                               # 50점 미만


def process(text):                              # ④ 한 건을 검사하고 보정한 뒤 판정합니다.
    value, err = parse_score(text)              # 정수와 오류를 나누어 받습니다.
    if err:
        return None, None, err                  # 오류가 있으면 보정과 판정을 생략합니다.
    score = normalize(value)                    # 보정한 점수를 저장합니다.
    return score, to_grade(score), None         # 점수, 등급, 오류 순서로 반환합니다.


def process_all(texts):                         # ⑤ 전체 결과를 출력하고 등급별로 셉니다.
    counts = {}                                 # 등급별 건수를 저장합니다.
    for text in texts:
        score, grade, err = process(text)       # 원본 문자열을 한 건씩 처리합니다.
        if err:
            print(f"  {text!r} → 오류: {err}")  # !r로 따옴표와 원본 공백을 보여 줍니다.
            continue                            # 오류는 집계에서 빼고 다음 입력으로 넘어갑니다.
        print(f"  {text!r} → {score}점 {grade}")
        counts[grade] = counts.get(grade, 0) + 1  # 처음 나온 등급은 0부터 셉니다.
    return counts                               # 모든 입력을 처리한 뒤 한 번만 반환합니다.


if __name__ == "__main__":
    print("등급별:", process_all(raw))           # 이 파일을 직접 실행할 때만 결과를 출력합니다.
