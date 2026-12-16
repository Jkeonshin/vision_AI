


# 문자열 검색 - in / find / count

#==============================================================================
log = "[09:15:23] CAM01 위험감지 점수78 / CAM02 정상 / CAM01 위험감지"

# 1. in - 있는지 없는지 (True / False)
print("위험" in log)              #print("위험" ____ log)            # True
print("화재" in log)              #print("화재" ____ log)            # False
print("화재" not in log)          #print("화재" ____ ____ log)       # True  ← '없는지' 확인

#==============================================================================

# 2. find - 어디에 있는지 (위치 번호)
print(log.find("CAM01"))     #print(log.____("CAM01"))          # 11     
print(log.find("화재"))       #print(log.find("화재"))            # -1

# find 결과로 슬라이싱
pos = log.find("CAM02")
print(log[pos:])               #print(log[____:])                 # CAM02 정상 / CAM01 위험감지
print(log[pos:pos + 5])        #print(log[pos:pos + ____])        # CAM02  (5글자)

#==============================================================================

# 3. count - 몇 번 나오는지
print(log.count("CAM01"))          #print(log.____("CAM01"))          # 2
print(log.count("정상"))            #print(log.count("정상"))           # 결과를 예상해 보세요: ____
print(log.count("화재"))            #print(log.count("화재"))           # 결과를 예상해 보세요: ____
print(log.count("위험"))            #print(log.count("위험"))           # 결과를 예상해 보세요: ____  (왜 그럴까?)


#==============================================================================

# 4. 대소문자 구분
status = "WARN: helmet off"
print("warn" in status)                 # 결과를 예상해 보세요: -> False
print("warn" in status.lower())         #print("warn" in status.____())          # True  ← 소문자로 맞춘 뒤 검색


#==============================================================================

# True
# False
# True
# 11
# -1
# CAM02 정상 / CAM01 위험감지
# CAM02
# 2
# 1
# 0
# 2
# False
# True