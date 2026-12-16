# 슬라이드 18. 실습 - 키워드 인수로 함수 호출
def log(time, camera, event, score, worker):
    print(f"[{time}] {camera} {worker} - {event} ({score}점)")

# (1) 위치 인수 : 순서를 정확히
log("09:15", "CAM03", "PPE미착용", 72, "이작업")

# (2) 키워드 인수 : 순서가 달라도 된다
log(worker="김안전", score=45, event="정상", camera="CAM01", time="10:00")

# (3) 기본값 None + 있을 때만 출력
def alert(message, level="주의", camera=None, time=None):
    text = f"⚠️ [{level}] {message}"
    if camera is not None:
        text += f" / {camera}"
    if time is not None:
        text += f" / {time}"
    print(text)

alert("조끼 미착용")
alert("낙상 감지", level="위험", camera="CAM02")
alert("점검 완료", time="18:00")