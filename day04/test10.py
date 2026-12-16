workers = ["김안전", "이작업", "박관리"]
times = ["09:00", "09:15", "09:30"]
ppe = [True, False, True]

# (1) 두 명단 zip
for name, time in zip(workers, times):
    print(f"{time} {name} 입장")

# (2) 세 명단 zip + 조건
for name, time, p in zip(workers, times, ppe):
    mark = "✓" if p else "✗"
    print(f"{mark} {time} {name}")

# (3) enumerate + zip : 괄호로 묶어서 받는다
for i, (name, time) in enumerate(zip(workers, times), start=1):
    print(f"{i}. {name} {time}")