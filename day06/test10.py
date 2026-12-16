

# 실습. PPE 점검 시스템 만들기
# 목표: 필수 보호구를 집합으로 두고 작업자별·팀별·종류별 미착용을 집계한다
# 문제
# 문제 작업자 4명의 착용 보호구를 필수 보호구와 비교해 점검 결과를 집계하라.
# 데이터 REQUIRED helmet, vest, shoes
# workers ID: name, team, ppe: 착용 보호구 집합 4명
# 출력
# ① 작업자마다 완전 착용 이름: 완전 착용 / 아니면 이름: 빠진 것 미착용
# ② 팀별 미착용: 팀: 인원
# ③ 종류별 부족: 보호구: 빠진 사람 수
# ④ 2개 이상 빠진 사람 위험 작업자: ...
# 출력 예 일부
# X이작업: shoes, vest 미착용
# 위험 작업자: 이작업, 정안전

# 힌트
# • 빠진 것 REQUIRED infoppe 차
# 집합
# • 빈 집합은 False if missing: 이면 미
# 착용
# • 팀별·종류별은 카운터 패턴 dk
# d.getk, 0 1
# • 종류별은 빠진 것마다 for item in
# missing:
# • 빠진 개수는 lenmissing



REQUIRED = {"helmet", "vest", "shoes"}
workers = {
    "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
    "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
    "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
    "W004": {"name": "정안전", "team": "B팀", "ppe": set()},
}

# (1) 작업자마다 완전 착용 이름: 완전 착용 / 아니면 이름: 빠진 것 미착용

#빠진 사람수 
missing_count = {}

#미착용인원
team_bad = {}

#2개이상 빠진사람 
danger = []

for wid, info in workers.items():
    missing = REQUIRED - info["ppe"]

    if missing:
        print(f"{info['name']}: {sorted(missing)} 미착용")
        team_bad[info['team']] = team_bad.get(info['team'], 0) + 1
        for item in missing:
            missing_count[item] = missing_count.get(item, 0) + 1

        # 장비가 여러 개 빠져도 사람은 한 번만 등록한다.
        if len(missing) >= 2:
            danger.append(info['name'])
    else:
        print(f"{info['name']}: 완전 착용")

print(f"팀별 미착용: {team_bad}")
print(f"종류별 부족: {missing_count}")
print(f"2개 이상 빠진 사람 위험 작업자: {danger}")

