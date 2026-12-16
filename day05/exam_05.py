# 슬라이드 13. 실습 - remove·pop으로 안전 삭제하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① "박관리", "홍길동"을 차례로 지우되, 명단에 있을 때만 지운다
# 있으면 "○ 삭제", 없으면 "○ 없음"
# ② 처리 큐가 빌 때까지 앞에서부터 하나씩 꺼내 "처리: ○" 출력
# ③ 로그 0번을 del로 지우고 출력, clear로 모두 지우고 출력
#
# 확인: 없는 값을 그냥 remove하면 ValueError가 난다

workers = ["김안전", "이작업", "박관리"]

# (1) 없는 값을 지우면 에러 → in으로 먼저 확인
for target in ["박관리", "홍길동"]:
 if target in workers:
    workers.remove(target)
    print(f"{target} 삭제")
 else:
    print(f"{target} 없음")
    print(workers)

# (2) pop으로 처리 큐 비우기
queue = ["A", "B", "C"]
while len(queue) > 0:
 print(f"처리: {queue.pop(0)}")

# (3) del과 clear
logs = ["로그1", "로그2", "로그3"]
del logs[0]
print(logs)
logs.clear()
print(logs)

