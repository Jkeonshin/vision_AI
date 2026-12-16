cameras = ["CAM01", "CAM02", "CAM03"]
workers = ["김안전", "이작업", "박관리", "정안전"]

# (1) 카메라 × 작업자 매트릭스
total = 0
for cam in cameras:
    print(f"[{cam}]")
    for w in workers: # 4번 반복
        total += 1    # 1씩 증가
        print(f"  → {w}")
print(f"총 {total}건 ({len(cameras)} × {len(workers)})")

# (2) 시간대 × 카메라 점검표
for hour in range(9, 12):
    line = f"{hour:02d}시 |"
    for cam in cameras:
        line += f" {cam} ✓"
    print(line)