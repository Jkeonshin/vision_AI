# STEP 1. 안전 점수 5개 준비
ppe = 18         # 보호구 착용
training = 15    # 안전 교육
inspection = 17  # 장비 점검
cleanup = 16     # 정리 정돈
procedure = 15   # 작업 절차

# STEP 2. 합계, 평균, 백분율 계산
total = ppe + training + inspection + cleanup + procedure
average = total / 5
percent = total / (20 * 5) * 100

print("합계", total)                 # 81
print("평균", average)               # 16.2
print("백분율", percent, "%")         # 81.0 %
print("5로 나눈 나머지", total % 5)   # 1

# STEP 3. 보호구는 1.5배, 교육은 1.2배로 계산
weighted = ppe * 1.5 + training * 1.2 + inspection + cleanup + procedure
print("가중치 적용 점수", weighted)   # 93.0

# STEP 4. 위반 횟수 × 1회 감점만큼 빼기
violations = 2
penalty = violations * 3
final_score = weighted - penalty
print("최종 점수", final_score)       # 87.0