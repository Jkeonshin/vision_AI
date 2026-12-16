
print('='*30)  
t = "2026-04-30 09:15:23"

print(t[0:4])     #연
print(t[5:7])     #월
print(t[8:10])    #일
print(t[11:13])   #시
print(t[14:16])   #분
print(t[17:19])   #초

print('='*30)  

log = "[2026-04-30 09:15:23] 안전모 미착용"

time_part = log[:21]    # 앞 21글자 (시각)
message = log[22:]      # 22번 인덱스부터 끝까지 (메시지)
end_part = log[-4:]     # 뒤에서 4글자 (끝)

print("시각:", time_part)
print("메시지:", message)
print("끝:", end_part)

print('='*30)  

timestamp = "2026-04-30 09:15:23"

reversed_str = timestamp[::-1]  # 전체를 뒤에서부터 1칸씩 (역순)
every_two = timestamp[::2]      # 처음부터 끝까지 2칸 간격으로 추출

print("역순:", reversed_str)
print("두글자씩:", every_two)







