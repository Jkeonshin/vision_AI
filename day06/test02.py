# 실습. 정보 업데이트와 만료 처리
# 목표: 작업자 정보를 업데이트하고 만료된 정보를 안전하게 삭제한다
# 조건
# ① 없는 키 team에 안전팀 을 넣어 추가, 점수는 85로 수정
# ② update로 grade A, zone B구역 을 한 번에 넣기
# ③ 만료된 temppass를 pop으로 지우면서 값을 받아 만료 처리:
# ④ 있을지 모르는 token은 기본값 None을 주고 pop
# 확인: 마지막 출력에 temppass가 없어야 한다


worker = {"id": "W2026045", "name": "김안전", "score": 78, "temp_pass": "T-0412"}

# (1) 추가와 수정 : 같은 문법, 키가 있느냐 없느냐의 차이
worker["team"] = "안전팀"
worker["score"] = 85
print(worker)

# (2) 여러 항목을 한 번에
worker.update({"grade": "A", "zone": "B구역"})
print(worker)

# (3) 만료된 임시출입증 삭제 : 값도 돌려받기
expired = worker.pop("temp_pass")
print(f"만료 처리: {expired}")

# (4) 없을 수도 있는 키 안전 삭제
token = worker.pop("token", None)
print(f"token: {token}")
print(worker)