import enum


detections = "OOOXOOXXXOOOOXXOOOOO"  

violations = 0 #위반 횟수
for frame, mark in enumerate(detections, start=1):
    if mark == "X":
        violations += 1
        print(f"프레임 {frame:02d}: 안전모 미착용")
    #(0, O)
    #(1, O)
    #(2, O)
#위반 비율
rate = violations / len(detections) * 100
print(f"전체 {len(detections)} 프레임 중 위반 {violations}회 ({rate:.0f}%)")

streak = 0 #위반
for frame, mark in enumerate(detections, start=1):
    #(1, O) => streak = 0
    #(2, O) => streak = 0
    #(3, O) => streak = 0
    #(4, X) => streak = 1
    #(5, O) => streak = 0
    #(6, O) => streak = 0
    #(7, X) => streak = 1
    #(8, X) => streak = 2
    #(9, X) => streak = 3
    if mark == "X":
        streak += 1
        if streak == 3:
            print(f"프레임 {frame:02d}: 3프레임 연속 미착용 - 알림")
    else:
        streak = 0


