
# (1) 기준 이상 개수 세기
def count_danger(scores, limit):
    count = 0
    for s in scores:
        if s >= limit:
            count += 1
    return count

# (2) 미착용자 이름 목록 : 이름과 착용 여부가 짝
def find_missing(names, helmets):
    missing = []
    for name, ok in zip(names, helmets):
        if not ok:
            missing.append(name)
    return missing

# (3) 평균
def average(scores):
    return sum(scores) / len(scores)

scores = [78, 65, 92, 45, 70]
names = ["김안전", "이작업", "박관리"]
helmets = [True, False, False]
print(f"70점 이상 {count_danger(scores, 70)}명, 80점 이상 {count_danger(scores, 80)}명")
print(f"헬멧 미착용: {find_missing(names, helmets)}")
print(f"평균 {average(scores):.1f}점")