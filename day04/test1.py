
workers = ["김안전", "이작업", "박관리", "정안전"]
scores = [78, 65, 92, 45]

# (1) 명단을 하나씩 순회
for worker in workers:
    print(f"{worker} 점검 중...")
#김안전 점검 중...
#이작업 점검 중...
#박관리 점검 중...
#정안전 점검 중...

# (2) 번호(i)로 두 명단을 함께 : 같은 번호 = 같은 사람
for i in range(len(workers)):   # 길이를 나타내는 workers
    print(f"{workers[i]}: {scores[i]}점")
#김안전: 78점
#이작업: 65점
#박관리: 92점
#정안전: 45점

# (3) range로 N명 시뮬레이션  - 1번부터 3번까지 출력
for n in range(1, 4):
    print(f"작업자 {n}번 입장")
#작업자 1번 입장
#작업자 2번 입장
#작업자 3번 입장

# (4) 문자열 순회 : 카메라 ID를 한 글자씩
for ch in "CAM07":
    print(ch, end=" ")  #end 출력이 끝난뒤에 붙는다  
print()
# C A M 0 7 

