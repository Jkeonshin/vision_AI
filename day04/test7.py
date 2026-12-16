workers = ["김안전", "이작업", "박관리", "정안전"]
helmets = [True, False, True, False]
vests = [True, True, False, False]

# (1)(2) 헬멧 미착용 수 세기 + 이름 출력
no_helmet = 0
for i in range(len(workers)):
    if not helmets[i]:
        no_helmet += 1
        print(f"✗ {workers[i]} 헬멧 미착용")
print(f"미착용 {no_helmet}명 / 전체 {len(workers)}명")

# (3) 헬멧과 조끼 모두 착용한 사람 세기
both = 0
for i in range(len(workers)):
    if helmets[i] and vests[i]:
        both += 1
print(f"완전 착용 {both}명")