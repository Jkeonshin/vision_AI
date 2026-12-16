# 타임스탬프 슬라이싱

# STEP 1. 타임스탬프에서 날짜·시간 꺼내기
ts = "2026-04-30 09:15:23"
#     2 0 2 6 - 0 4 - 3 0   0 9 : 1 5 : 2 3
#     0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18

date = ts[:10]      # 2026-04-30
time = ts[11:]      # 09:15:23
year = ts[:4]       # 2026
month = ts[5:7]     # 04
day = ts[8:10]      # 30
hour = ts[11:13]    # 09
minute = ts[14:16]  # 15
second = ts[17:]    # 23

print("=" * 30)
print(f"STEP 1. {ts}")
print(f"날짜: {date}")
print(f"시간: {time}")
print(f"연: {year}, 월: {month}, 일: {day}")
print(f"시: {hour}, 분: {minute}, 초: {second}")
print(f"길이: {len(ts)}")     # 19
print(f"{year}년 {month}월 {day}일 {hour}시 {minute}분")

# STEP 2. 로그 한 줄에서 시각과 메시지 나누기
log = "[2026-04-30 09:15:23] CAM01 위험감지 점수78"
#      [ = 0번, 시각 = 1~19번, ] = 20번, 공백 = 21번, 메시지 = 22번부터

log_time = log[1:20]    # 2026-04-30 09:15:23
message = log[22:]      # CAM01 위험감지 점수78
last4 = log[-4:]        # 점수78
score = log[-2:]        # 78

print("=" * 30)
print("STEP 2. 로그 분해")
print(f"시각: {log_time}")
print(f"메시지: {message}")
print(f"마지막 4글자: {last4}")
print(f"점수: {score}")
print(f"점수 + 10 = {int(score) + 10}")   # 계산하려면 int로 변환

# STEP 3. 스텝 슬라이싱
word = "VISIONAI"
#       V I S I O N A I
#       0 1 2 3 4 5 6 7

print("=" * 30)
print(f"STEP 3. {word}")
print(f"[::-1] = {word[::-1]}")   # IANOISIV (뒤집기)
print(f"[::2]  = {word[::2]}")    # VSOA (0, 2, 4, 6번)
print(f"[1::2] = {word[1::2]}")   # IINI (1, 3, 5, 7번)
print(f"[:6]   = {word[:6]}")     # VISION
print(f"[-2:]  = {word[-2:]}")    # AI
print("=" * 30)


####################################################################################