# workers = ["김안전", "이작업", "박관리"]

# for i,name in enumerate(workers):
#     print(f"{i} : {name}") 



workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]

# (1) 번호 매기기
for i, name in enumerate(workers,1):    # start=1 옵션을 주면 1부터 시작
    print(f"{i}번 작업자: {name}")

# (2) 진행 표시 [1/5]
for i, name in enumerate(workers, start=1):
    print(f"[{i}/{len(workers)}] {name} 점검 중...")

# (3) 첫 번째와 마지막만 다르게
for i, name in enumerate(workers, start=1):
    if i == 1:
        print(f"{name} - 첫 점검")
    elif i == len(workers):
        print(f"{name} - 마지막 점검")