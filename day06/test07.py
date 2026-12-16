# 실습. 이름: 점수 변환
# 목표: 딕셔너리 컴프리헨션으로 변환·필터링·뒤집기를 익힌다
# 조건
# ① 이름 리스트와 점수 리스트를 zip으로 묶어 이름 점수
# ② 모든 점수에 5 한 새 딕셔너리
# ③ 80점 이상만 남긴 딕셔너리
# ④ 키와 값을 뒤집어 점수 이름 을 만들고 92점인 사람 출력
# 확인 ④는 정안전

names = ["김안전", "이작업", "박관리", "정안전"]
scores = [78, 85, 65, 92]

# (1) 두 리스트 → 딕셔너리
name_score = {n: s for n, s in zip(names, scores)}
print(name_score)

# (2) 변환 : 모두 +5
bonus = {n: s + 5 for n, s in name_score.items()}
print(bonus)

# (3) 고르기 : 80점 이상
high = {n: s for n, s in name_score.items() if s >= 80}
print(high)

# (4) 뒤집기 : 점수 → 이름
by_score = {s: n for n, s in name_score.items()}
print(by_score[92])