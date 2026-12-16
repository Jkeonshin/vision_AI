# 슬라이드 9. 실습 - in으로 명단 검색하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 이름을 입력받아 등록 명단에 있으면 "✓ 이름: 등록", 없으면 "✗ 이름: 미등록"
#   ② CAM03이 활성 카메라 목록에 없으면 "⚠️ CAM03 꺼져 있음"
#   ③ 들어온 이벤트 중 위험 키워드 목록에 있는 것만 "⚠️ 이벤트" 출력
#
#   확인: 김안전 / 홍길동 두 번 실행, ③은 낙상감지·PPE미착용 2건

registered = ["김안전", "이작업", "박관리"]
active_cams = ["CAM01", "CAM02", "CAM04"]
danger_kw = ["위험감지", "낙상감지", "PPE미착용"]

# (2) 작업자 등록 여부
# ① 이름을 입력받아 등록 명단에 있으면 "✓ 이름: 등록", 없으면 "✗ 이름: 미등록"
target = input("이름: ").strip()
if target in registered:
    print(f"✓ {target}: 등록")
else:
    print(f"✗ {target}: 미등록")

# (3) 카메라 활성 여부
# ② CAM03이 활성 카메라 목록에 없으면 "⚠️ CAM03 꺼져 있음"
cam = "CAM03"
if cam not in active_cams:
    print(f"⚠️ {cam} 꺼져 있음")

# (4) 들어온 이벤트 일괄 분류
# ③ 들어온 이벤트 중 위험 키워드 목록에 있는 것만 "⚠️ 이벤트" 출력
incoming_events = ["정상", "낙상감지", "정상", "PPE미착용"]
for e in incoming_events:
    if e in danger_kw:
        print(f"⚠️ {e}")

