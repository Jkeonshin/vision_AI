# 12월 9일 실습 ⑥ — try와 except로 예상한 오류 처리하기

# (1) 문자열을 정수로 변환하고, 실패하면 None을 반환한다.
def to_int(text):
    try:
        return int(text)  # "85"를 정수 85로 바꾼다.
    except ValueError:    # "8 5"나 ""는 정수로 변환할 수 없다.
        return None       # 변환 실패를 숫자 0과 구분한다.


print(to_int("85"), to_int("8 5"), to_int(""))


# (2) 점수의 평균을 구하고, 빈 리스트면 0을 반환한다.
def safe_average(scores):
    try:
        return sum(scores) / len(scores)  # 점수 합계를 점수 개수로 나눈다.
    except ZeroDivisionError:             # 빈 리스트는 길이가 0이라 나눌 수 없다.
        return 0


print(safe_average([70, 80]), safe_average([]))


# (3) 사번으로 작업자를 조회하고, 없는 사번이면 "미등록"을 반환한다.
workers = {"W001": "김안전", "W002": "이작업"}


def find_worker(wid):
    try:
        return workers[wid]  # 사번을 키로 사용해 이름을 찾는다.
    except KeyError:         # 딕셔너리에 해당 키가 없을 때 실행된다.
        return "미등록"


print(find_worker("W001"), find_worker("W009"))


# (4) 문자열을 하나씩 정수로 변환하며 성공과 실패를 센다.
raw = ["85", "abc", "42", "", "91"]
ok, fail = 0, 0  # 성공과 실패 횟수를 각각 0으로 초기화한다.

for r in raw:
    try:
        int(r)     # 변환 가능 여부만 확인한다.
        ok += 1    # 변환에 성공해야 이 줄까지 실행된다.
    except ValueError:
        fail += 1  # 변환에 실패하면 이 줄을 실행하고 다음 값으로 넘어간다.

print(f"성공 {ok}건, 실패 {fail}건")
