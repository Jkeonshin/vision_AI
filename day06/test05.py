# 실습. items로 작업자 정보 출력
# 목표: 다양한 반복문 패턴으로 딕셔너리 데이터를 처리한다
# 조건
# ① 작업자 ID name, score 중첩 딕셔너리를 items로 돌며
# W001 김안전: 78점 형식으로 출력
# ② 80점 이상만 우수: 이름 출력
# ③ 점수만 모은 리스트로 평균을 소수점 첫째 자리까지
# 확인: 우수 2명, 평균 85.0점


workers = {
    "W001": {"name": "김안전", "score": 78},
    "W002": {"name": "이작업", "score": 92},
    "W003": {"name": "박관리", "score": 85},
}

# (1) 바깥은 items()로, 안쪽은 키로
for wid, info in workers.items():
    print(f"{wid} {info['name']}: {info['score']}점")

# (2) 80점 이상만
for wid, info in workers.items():
    if info['score'] >= 80:
        print(f"  우수: {info['name']}")

# (3) 평균 : 점수만 모은 리스트
scores = [info["score"] for info in workers.values()]
print(f"평균 {sum(scores) / len(scores):.1f}점")