# 실습. 중복·교집합 처리
# 목표 집합 연산으로 중복 제거, 교집합·차집합을 만든다
# 조건
# ① 감지 로그에서 중복을 없애 카메라 종류와 대수 출력
# ② 오전·오후 작업자로 오늘 전원 합, 종일 근무 교, 오전만 차
# ③ 필수 보호구 집합에서 착용한 것을 빼 미착용 목록
# 확인: 카메라 3대, 종일 근무 박관리, 미착용 shoes·vest

log = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM03"]
cams = set(log)
print(f"카메라 {len(cams)}대: {sorted(cams)}")

# (2) 오전·오후 작업자
morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}
print("오늘 전원:", sorted(morning | afternoon))
print("종일 근무:", morning & afternoon)
print("오전만:", sorted(morning - afternoon))

# (3) 빠진 보호구
required = {"helmet", "vest", "shoes"}
worn = {"helmet"}
print("미착용:", sorted(required - worn))