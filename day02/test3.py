# STEP 1. 임계값 설정
DANGER = 70
WARN = 50
SAFE = 30

# STEP 2. 점수 하나를 기준값과 비교하고 결과를 변수에 저장
score = 70
is_danger = score >= DANGER
above_warn = score > WARN
below_safe = score < SAFE

print("위험 기준 이상인가?", is_danger)  
print("경고 기준을 넘었나?", above_warn) 
print("안전 기준보다 낮은가?", below_safe) 

# STEP 3. 작업자 3명의 위험 점수 비교
worker_a = 70
worker_b = 50
worker_c = 70

print("A가 B보다 높은가?", worker_a > worker_b)   
print("A와 C가 같은가?", worker_a == worker_c)    
print("B와 C가 다른가?", worker_b != worker_c)    

# STEP 4. 점수가 0 이상 100 이하인지 확인
print("점수 범위가 맞나?", 0 <= score <= 100)     