'''
문) 0~23시까지 한 시간씩 돌며 시간대별 상태 
시간대 기준 
- 심야: 0~5시
- 아침 점검: 6~8시
- 정규 작업: 9~17시
- 야간: 18~23시
'''
night, morning, work, evening = 0, 0, 0, 0  

for hour in range(24):
    if 0 <= hour < 6:
        status, limit = "심야", 50
        night += 1
    elif 6 <= hour < 9:
        status, limit = "아침 점검", 60
        morning += 1
    elif 9 <= hour < 18:
        status, limit = "정규 작업", 70
        work += 1
    else:
        status, limit = "야간", 60
        evening += 1

    print(f"{hour:02d}:00 {status} (경보 기준 {limit}점)")
print(f"심야 {night}h, 아침 {morning}h, 정규 {work}h, 야간 {evening}h")