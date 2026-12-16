# 강사 예시의 점수 경계와 조치에 표시 색상을 붙인다. 색상은 실습용이다.
score = int(input("위험 점수: "))
if score >= 90:
    grade, color, action = "매우 위험", "빨강", "작업 중지"
elif score >= 70:
    grade, color, action = "위험", "주황", "관리자 호출"
elif score >= 50:
    grade, color, action = "주의", "노랑", "감시 강화"
elif score >= 30:
    grade, color, action = "경고", "파랑", "경고 표시"
else:
    grade, color, action = "정상", "초록", "정상 운영"
print(f"{grade} ({score}점) | {color} | {action}")
