# 실습. PPE·시간·위치 정보 통합
# 목표: 작업자별 PPE 상태·위치·시간을 중첩 딕셔너리로 통합 관리한다
# 조건
# ① workersW002ppevest처럼 3단계로 꺼내기
# ② 헬멧·조끼 중 하나라도 없으면 이름 구역 시각 출력
# ③ 이작업이 조끼를 착용 안쪽 값을 True로 바꾼다
# ④ 완전 착용 인원을 세어 완전 착용 /3명
# 확인: ②에서 2명, ④에서 2/3명

workers = {
    "W001": {"name": "김안전", "zone": "A구역", "time": "09:00",
             "ppe": {"helmet": True, "vest": True}},
    "W002": {"name": "이작업", "zone": "B구역", "time": "09:10",
             "ppe": {"helmet": True, "vest": False}},
    "W003": {"name": "박관리", "zone": "B구역", "time": "09:20",
             "ppe": {"helmet": False, "vest": False}},
}

# (1) 3단계 접근
print(workers["W002"]["ppe"]["vest"])        # False

# (2) 미착용자 이름과 위치
for wid, info in workers.items():
    if not (info["ppe"]["helmet"] and info["ppe"]["vest"]):
        print(f"✗ {info['name']} ({info['zone']} {info['time']})")

# (3) 현장 조치 후 갱신 : 이작업이 조끼를 착용
workers["W002"]["ppe"]["vest"] = True

# (4) 완전 착용 인원
complete = 0
for info in workers.values():
    if info["ppe"]["helmet"] and info["ppe"]["vest"]:
        complete += 1
print(f"완전 착용 {complete}/{len(workers)}명")