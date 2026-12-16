logs = ["09:00 정상", "", "09:15 위험", "   ", "09:30 정상"]

# (1) 빈 줄 건너뛰기
for log in logs:
    #if log == "":
    if not log.strip():
        continue              # 빈 줄이면 아래를 건너뛰고 다음 줄로
    print(f"처리: {log}")

# (2) 주석 줄(#으로 시작) 건너뛰기
config_lines = ["# 카메라 설정", "CAM01=ON", "# 끈 카메라", "CAM02=OFF"]
for line in config_lines:
    if line[0] == "#":
        continue
    print(f"설정: {line}")

# (3) 무효 점수(0~100 밖) 건너뛰기
scores = [78, -1, 92, 150, 45]
for s in scores:
    if not (0 <= s <= 100):
        continue
    print(f"유효 점수 {s}")