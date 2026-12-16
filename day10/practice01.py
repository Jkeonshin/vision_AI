# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)
import shutil
if not Path("data").exists():
    shutil.copytree(_file.parents[1] / "inputs", "data")

# 정답 출력 : 처리 26, 깨진줄 3, WARN 15, 유형별 {"헬멧미착용": 5, ...}, 평균신뢰도 0.85
import json

def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

def parse_file(path):
    events, bad = [], 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except (IndexError, ValueError):
                bad += 1
    return events, bad

def count_by(events, key):
    counts = {}
    for e in events:
        counts[e[key]] = counts.get(e[key], 0) + 1
    return counts

def summarize(events, bad):
    warns = [e for e in events if e["수준"] == "WARN"]
    # [버그 수정] WARN 신뢰도 합을 전체 개수(len(events))로 나누고 있었음 → WARN 개수(len(warns))로 나누도록 수정
    avg = sum([e["신뢰도"] for e in warns]) / len(warns)
    return {"처리": len(events), "깨진줄": bad, "WARN": len(warns),
            "구역별": count_by(warns, "위치"),
            # [버그 수정] 유형별인데 "위치"(구역)로 세고 있었음 → "유형"으로 세도록 수정
            "유형별": count_by(warns, "유형"),
            "평균신뢰도": round(avg, 2)}

events, bad = parse_file("data/control_log.txt")
print(json.dumps(summarize(events, bad), ensure_ascii=False))