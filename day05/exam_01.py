

# ① 명단 workers의 전체 인원을 "전체: ○명"으로 출력
workers = ["김안전", "이작업", "박관리", "정안전"]
print(f"전체: {len(workers)}명")

#② 인덱싱으로 첫 번째와 마지막 작업자를 "첫: ○, 마지막: ○"으로 출력
print(f"첫: {workers[0]}, 마지막: {workers[-1]}")

#③ for로 모든 작업자를 " - 이름" 형식으로 출력
for w in workers:
 print(f" - {w}")

#④ 2번 자리 작업자를 "김관리"로 바꾼 뒤 명단 전체 출력
workers[2] = "김관리"
print(workers)