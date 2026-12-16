access_log = [("08:50", "김안전", "입장", "정문"), ("09:10", "김안전", "이동", "고압설비실"),
              ("09:00", "이작업", "입장", "정문"), ("09:30", "이작업", "이동", "A구역"),
              ("09:40", "박관리", "입장", "정문"), ("10:00", "박관리", "이동", "고압설비실"),
              ("10:20", "박관리", "퇴장", "정문")]
danger_zones = {"고압설비실"}

inside = set()      # 지금 현장 안에 있는 사람
paths = {}          # 이름 → [(시간, 구역), ...]
visitors = {}       # 구역 → {방문자}

for time, name, action, zone in access_log:
    if action == "입장":
        inside.add(name)
    elif action == "퇴장" and name in inside:
        inside.remove(name)

    if name not in paths:
        paths[name] = []
    paths[name].append((time, zone))
    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)


print(f"현재 안: ", sorted(inside))
#"연결문자".join(리스트)
# fruits = ["사과", "배", "포도"]
# print("%".join(fruits))
# print("->".join(fruits))
print(paths)
for name, route in paths.items():
    print(f" {name} : {"->".join(z for t, z in route)}")
danger_vistors = set()
for zone in danger_zones:
    danger_vistors = danger_vistors | visitors.get(zone, set())

print(f"위험구역 방문자 {sorted(danger_vistors)}")
print(f"지금 확인할 사람 {sorted(inside & danger_vistors)}")