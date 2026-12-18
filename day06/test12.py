# 12월 7일 실습 — 현재 현장에 남아 있는 사람 중 위험구역 방문자를 찾는다.
# 출입 기록 한 건의 순서는 (시각, 이름, 동작, 구역)이다.
access_log = [
    ("08:50", "김안전", "입장", "정문"),
    ("09:10", "김안전", "이동", "고압설비실"),
    ("09:00", "이작업", "입장", "정문"),
    ("09:30", "이작업", "이동", "A구역"),
    ("09:40", "박관리", "입장", "정문"),
    ("10:00", "박관리", "이동", "고압설비실"),
    ("10:20", "박관리", "퇴장", "정문")
]
danger_zones = {"고압설비실"}  # 위험구역 이름을 모은 집합

inside = set()  # 현재 현장에 있는 사람을 중복 없이 관리한다.
paths = {}      # 이름별로 (시각, 구역)을 순서대로 저장한다.
visitors = {}   # 구역별로 방문한 사람의 이름을 집합에 저장한다.

for time, name, action, zone in access_log:
    # ① 입장하면 추가하고 퇴장하면 제거한다. 이동은 현장 인원에 영향을 주지 않는다.
    if action == "입장":
        inside.add(name)
    elif action == "퇴장" and name in inside:
        inside.remove(name)

    # ② 처음 나온 이름이면 빈 리스트를 만들고, 퇴장 경로까지 기록한다.
    if name not in paths:
        paths[name] = []
    paths[name].append((time, zone))

    # ③ 같은 구역을 여러 번 방문해도 이름은 한 번만 저장한다.
    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)

# ④ 모든 위험구역의 방문자를 합친다. 방문 기록이 없는 구역은 빈 집합으로 처리한다.
danger_visitors = set()
for zone in danger_zones:
    danger_visitors |= visitors.get(zone, set())

# ⑤ 두 집합에 모두 있는 사람만 남긴다.
check_now = inside & danger_visitors

print("현재 안:", sorted(inside))
for name, route in paths.items():
    zones = [zone for time, zone in route]  # 출력할 때는 구역 이름만 꺼낸다.
    print(f"{name}: {' → '.join(zones)}")

print("위험구역 방문자:", sorted(danger_visitors))
print("지금 확인할 사람:", sorted(check_now))
