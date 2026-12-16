# 슬라이드 17. 실습 - sorted로 점수 정렬하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① sorted로 오름차순 asc, 내림차순 desc를 새로 만든다
# ② 원본 scores가 그대로인지 출력해서 확인
# ③ 내림차순에서 상위 3개 top_3를 슬라이싱으로
# ④ 평균을 소수점 첫째 자리까지 출력
# ⑤ 이름 명단은 sort로 원본을 직접 정렬
#
# 확인: 상위 3 [92, 88, 85]

scores = [78, 85, 65, 92, 70, 88, 73]
print(scores)

# (1) sorted : 새 리스트
asc = sorted(scores) # 오름차순
desc = sorted(scores, reverse=True) # 내림차순

# ② 원본 scores가 그대로인지 출력해서 확인
print("오름차순:", asc)
print("내림차순:", desc)
print("원본:", scores)

# ③ 내림차순에서 상위 3개 top_3를 슬라이싱으로
top_3 = desc[:3]
print(f"상위 3: {top_3}")

# ④ 평균을 소수점 첫째 자리까지 출력
print(f"평균: {sum(scores) / len(scores):.1f}")

# ⑤ 이름 명단은 sort로 원본을 직접 정렬
names = ["정안전", "김안전", "박관리"]
names.sort()
print(names)