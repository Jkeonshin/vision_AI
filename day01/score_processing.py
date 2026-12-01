# score_processing.py
score = int(input("위험 점수 (0-100): "))


# 백분율•등급•텍스트
percent = float(score) 
grade = score // 20   # 0-19-0급
risk_text ="점수: " + str(score) # 두 작업자 점수 평균


s1 = int(input("작업자 1: "))
s2 = int(input("작업자 2: "))
print(f"평균: {(s1+s2)/2}, 최대: {max(s1,s2)}")