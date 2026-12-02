#목표: 위험 점수에 따라 5단계 메시지•색상•조치를 분기한다

# alert__generator. py
score = int(input("위험 점수: "))

if score >= 90: 
    grade ="매우위험"
elif score >= 70: 
    grade = "위험"
elif score >= 50: 
    grade = "주의"
else:
     grade = "정상"

print(f"{grade} ({score}점)")



