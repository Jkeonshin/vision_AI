# work_decision.py
# 목표 : 시간대 / PPE / 점수를 고려한 다단계 분기판정 시스템 
# work_decision.py

hour = int(input("시각 (0~23): "))
helmet = input("헬멧? (y/n): ") == "y"
risk = int(input("위험 점수: "))

# 시간대별 가중치
if 9 <= hour < 18:
    factor = 1.0
elif 18 <= hour < 22:
    factor = 1.2
else:
    factor = 1.5

# 보정 점수 계산
adjusted = risk * factor

# 작업 허가 판정
if not helmet:
    print("거부: 헬멧 미착용")
elif adjusted >= 80:
    print(f"거부: 보정 점수 {adjusted:.1f}")
elif adjusted >= 60:
    print(f"조건부허가: 감독자 동행 ({adjusted:.1f})")
else:
    print(f"허가: 작업 가능 ({adjusted:.1f})")