# 12월 7일 실습 07 — PPE(개인 보호구) 점검 시스템 만들기
# 필수 보호구와 실제 착용한 보호구를 비교해 팀별 인원과 종류별 부족 수를 센다.

REQUIRED = {"helmet", "vest", "shoes"}  # 안전모, 조끼, 안전화
workers = {
    "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
    "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
    "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
    "W004": {"name": "정안전", "team": "B팀", "ppe": set()},  # 착용한 보호구가 없다.
}

team_bad = {}       # 팀별로 보호구가 하나라도 빠진 사람 수
missing_count = {}  # 보호구 종류별로 착용하지 않은 사람 수
danger = []         # 보호구가 두 개 이상 빠진 작업자 명단

for wid, info in workers.items():  # 사번과 작업자 정보를 한 쌍씩 꺼낸다.
    name = info["name"]
    team = info["team"]
    missing = REQUIRED - info["ppe"]  # 차집합으로 빠진 보호구만 찾는다.

    # ① 빠진 보호구가 없으면 완전 착용으로 출력하고 다음 작업자로 넘어간다.
    if not missing:
        print(f"{name}: 완전 착용")
        continue

    print(f"{name}: {sorted(missing)} 미착용")  # 항상 같은 순서로 표시한다.

    # ② 여러 개가 빠져도 팀별 인원은 한 사람당 한 번만 센다.
    team_bad[team] = team_bad.get(team, 0) + 1

    # ③ 종류별 집계에서는 빠진 보호구를 각각 한 번씩 센다.
    for item in sorted(missing):
        missing_count[item] = missing_count.get(item, 0) + 1

    # ④ 두 개 이상 빠진 사람의 이름을 한 번만 추가한다.
    if len(missing) >= 2:
        danger.append(name)

print("팀별 미착용:", team_bad)
print("종류별 부족:", missing_count)
print("위험 작업자:", danger)
