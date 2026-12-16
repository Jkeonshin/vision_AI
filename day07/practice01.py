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

# Before : 전역 변수를 바꾸는 함수
total_score = 0
event_count = 0
def add_event_old(score):
    global total_score, event_count
    total_score += score
    event_count += 1

add_event_old(45)
add_event_old(82)
add_event_old(67)
add_event_old(90)
print(f"이벤트 {event_count}건, 합계 {total_score}, 평균 {total_score/event_count:.1f}" )

# 여기에 코드를 작성하세요
def add_event(score, total, count):
    return total + score, count + 1

def average(total, count):
    if count == 0:
        return 0
    return total / count 

def show_status(total, count):
    print(f"이벤트 {count}건, 합계 {total}, 평균 {average(total, count):.1f}")

scores = [45, 82, 67, 90]
total, count = 0, 0
for s in scores:
    total, count = add_event(s, total, count)
show_status(total, count)
#print(f"빈 기록 평균: {average(1000000, 0)}")


