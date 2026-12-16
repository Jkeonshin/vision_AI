# 카메라별 이벤트 발생 횟수 카운트하기
events = ["CAM01", "CAM02", "CAM01", "CAM03", "CAM01", "CAM02"]

c1, c2, c3 = 0, 0, 0
for e in events:
    if e == "CAM01":
        c1 += 1
    elif e == "CAM02":
        c2 += 1
    elif e == "CAM03":
        c3 += 1
print(f"CAM01:{c1} CAM02:{c2}, CAM03:{c3}")

if c1 >= c2 and c1 >= c3:
    print("최다발생 : CAM01")
elif c2 >= c3:
    print("최다발생: CAM02")
else:
    print("최다발생: CAM03")

print(f"합계 {c1 + c2 + c3}건 / 이벤트 {len(events)}")