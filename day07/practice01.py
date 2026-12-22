# ■ 문제  전역 변수를 바꾸는 add_event_old를 순수 함수로 다시 만들어라.
# ■ 데이터  Before 코드 (global total_score, event_count) / scores = [45, 82, 67, 90]
# ■ 만들 함수
#    ① add_event(score, total, count) → (새 합계, 새 건수)
#    ② average(total, count) → 평균, 건수가 0이면 0
#    ③ show_status(total, count) → 출력만 담당
# ■ 출력  "이벤트 ○건, 합계 ○, 평균 ○" / "빈 기록 평균: ○"
# ■ 출력 예
#    이벤트 4건, 합계 284, 평균 71.0
#    빈 기록 평균: 0
#
# [힌트] 막히면 하나씩 보세요
#   • 순수 함수는 global 없이 받은 값으로만 계산한다
#   • 두 값 돌려주기 → return total + score, count + 1
#   • 받을 때 → total, count = add_event(s, total, count)
#   • 0으로 나누기 전에 → if count == 0: return 0
#   • 계산과 출력을 나눈다 → print는 show_status 안에만

# Before : 전역 변수를 바꾸는 함수 (비교용)
# total_score = 0
# event_count = 0
# def add_event_old(score):
#     global total_score, event_count
#     total_score += score
#     event_count += 1

scores = [45, 82, 67, 90]                         # 차례로 처리할 이벤트 점수입니다.


def add_event(score, total, count):               # ① 점수와 현재 합계, 건수를 받습니다.
    return total + score, count + 1               # 새 합계와 새 건수를 반환합니다.


def average(total, count):                        # ② 합계와 건수로 평균을 구합니다.
    if count == 0:                                # 기록이 없으면 나눗셈을 하기 전에
        return 0                                  # 0을 반환하고 함수를 끝냅니다.
    return total / count                          # 기록이 있으면 평균을 반환합니다.


def show_status(total, count):                    # ③ 출력은 이 함수에서만 합니다.
    avg = average(total, count)                   # 두 경우 모두 같은 평균 함수를 사용합니다.
    if count == 0:
        print(f"빈 기록 평균: {avg}")              # 빈 기록은 0으로 표시합니다.
    else:
        print(f"이벤트 {count}건, 합계 {total}, 평균 {avg:.1f}")  # 평균을 소수점 첫째 자리까지 표시합니다.


if __name__ == "__main__":                       # 파일을 직접 실행할 때만 실습을 진행합니다.
    total, count = 0, 0                           # 합계와 건수를 0부터 시작합니다.
    for s in scores:                              # 점수를 하나씩 꺼냅니다.
        total, count = add_event(s, total, count)  # 반환받은 두 값을 다음 계산에 사용합니다.
    show_status(total, count)                     # 네 건을 모두 처리한 결과를 출력합니다.
    show_status(0, 0)                             # 빈 기록의 평균도 확인합니다.
