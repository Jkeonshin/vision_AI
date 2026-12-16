workers = [("김안전", 78, "A팀"), ("이작업", 92, "B팀"),
           ("박관리", 65, "A팀"), ("정안전", 85, "B팀")]

# (1) 점수 높은 순
by_score = sorted(workers, key=lambda w: w[1], reverse=True)
print("점수순:", [w[0] for w in by_score])
#print(by_score)

# (2) 이름순 / 팀순
by_name = sorted(workers, key=lambda a:a[0])
print("이름순:", [w[0] for w in by_name])

# (3) 위험 1순위 작업자
top = by_score[0]
print(f"최우선 점검: {top[0]} ({top[1]}점, {top[2]})")