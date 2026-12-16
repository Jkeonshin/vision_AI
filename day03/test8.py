# 목표: 조건부 표현식으로 if-else를 한 줄로 줄인다

score = int(input("점수: "))
has_helmet = True

# (1) 단순 변환
status = '위험' if score >= 70 else '정상"'
#status = "안전" if has_helmet else "위험"
print(f"상태: {status}")

# (2) f-string 안에서   
print(f"헬멧: {'✓' if has_helmet else '✗'}")

# (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
level = "높음" if score >= 70 else "낮음"
print(f"위험도 {level}")