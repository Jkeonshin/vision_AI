# 교재에 처음 다섯 행 전체가 없어 출력 조건에 맞춘 예시를 사용한다.
events = [
    {"time":"09:00", "zone":"A구역", "type":"정상"},
    {"time":"09:10", "zone":"B구역", "type":"헬멧미착용"},
    {"time":"09:30", "zone":"A구역", "type":"조끼미착용"},
    {"time":"10:10", "zone":"B구역", "type":"헬멧미착용"},
    {"time":"10:30", "zone":"C구역", "type":"정상"},
]
events.append({"time":"10:50", "zone":"B구역", "type":"위험구역침범"})
types, zones, times = {}, {}, {}
for e in events:
    kind, zone, hour = e["type"], e["zone"], e["time"][:2]
    types[kind] = types.get(kind, 0) + 1
    if kind != "정상":
        zones[zone] = zones.get(zone, 0) + 1
        if hour not in times:
            times[hour] = []
        times[hour].append(e["time"])
print("유형별", types, "총", sum(types.values()))
print("구역별 위반", zones, "위반 구역", sorted(set(zones)))
for hour in sorted(times):
    print(hour + "시", times[hour])
if zones:
    worst = max(zones, key=zones.get)
    print(f"집중관리구역: {worst}({zones[worst]}건)")
