# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# (1) 로그 한 줄 → 이벤트 딕셔너리
def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

print(parse_line("2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91\n"))

# (2) 여러 줄 → 리스트
lines = ["2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91",
         "2026-12-03 09:20:44 INFO B구역 정상 0.99",
         "2026-12-03 09:33:05 WARN C구역 조끼미착용 0.72"]
events = [parse_line(l) for l in lines]
print(len(events), "건")

# (3) WARN만 "시각 구역 유형"
for e in events:
    if e["수준"] == "WARN":
        print(e["발생시각"][11:], e["위치"], e["유형"])

# (4) 출입 기록 한 줄 (쉼표 구분) → 딕셔너리
def parse_access(line):
    t, wid, zone, direction, helmet, vest = line.strip().split(",")
    return {"시각": t, "사번": wid, "구역": zone, "방향": direction,
            "PPE": helmet == "Y" and vest == "Y"}

print(parse_access("08:10,W004,B구역,IN,Y,N"))