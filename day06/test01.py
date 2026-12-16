# 실습. 작업자 정보 딕셔너리 만들기
# 목표 작업자 정보를 딕셔너리로 정의하고 다양한 방식으로 접근한다
# 조건
# ① 작업자 한 명을 딕셔너리로: id, name, team, score
# ② 키로 꺼내 ID: , 이름: / 팀: , 점수: 점 출력
# ③ 키 ppe에 리스트 helmet, vest를 넣고 보호구 개: ... 출력
# ④ 튜플 200, 300을 키로 써서 위험도 높음 을 꺼낸다
# 확인: 없는 키로 꺼내면 KeyError가 난다



#  작업자 한 명을 딕셔너리로: id, name, team, score
worker = {"id": "W2026045", "name": "김안전", "team": "안전팀", "score": 78}
print(worker)

# (2) 키로 꺼내기
print(f"ID: {worker['id']}, 이름: {worker['name']}")
print(f"팀: {worker['team']}, 점수: {worker['score']}점")


# (3) 값으로 리스트도 넣을 수 있다
worker["ppe"] = ["helmet", "vest"]
print(f"보호구 {len(worker['ppe'])}개")

# (4) 튜플을 키로 : 좌표 → 위험도
risk_map = {(50, 100): "중간", (200, 300): "높음"}
print(risk_map[(200, 300)])