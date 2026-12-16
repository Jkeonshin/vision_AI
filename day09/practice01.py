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

# ■ 문제  관제 로그 하루치를 요약해 reports/log_summary_20261203.json으로 저장하라.
# ■ 데이터  data/control_log.txt (주석·빈 줄·깨진 줄 포함)
# ■ 만들 함수
#    ① parse_line(line)  ② parse_file(path) → (이벤트 리스트, 깨진 줄 수)
#    ③ count_by(events, key)
#    ④ summarize(events, bad) → 처리·깨진줄·WARN 수, WARN의 구역별·유형별,
#       WARN 평균 신뢰도(소수 둘째), 장비오류 ["09:47 B구역", ...]
# ■ 출력  요약 딕셔너리를 json.dumps(indent=2)로 화면에도 출력
# ■ 출력 예 (일부)
#    "처리": 26, "깨진줄": 3, "WARN": 15,
#    "평균신뢰도": 0.85, "장비오류": ["09:47 B구역", "13:40 D구역"]
#
# [힌트] 막히면 하나씩 보세요
#   • ①②는 20번 실습 코드를 그대로 가져온다
#   • ③은 7일차 count_by
#   • WARN만 먼저 걸러 놓고 집계한다
#   • 평균은 리스트 컴프리헨션 + sum / len, round(값, 2)
#   • 화면 출력 → json.dumps(summary, ensure_ascii=False, indent=2)

from asyncio import events
import json, os
LOG = "data/control_log.txt"

def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

def parse_file(path):
    events, bad = [], []
    num = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            num += 1
            if not line.split() or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except (IndexError, ValueError):
                bad.append(num)
    return events, bad

def count_by(events, key):
    counts= {}
    for e in events:
        counts[e[key]] = counts.get(e[key], 0) + 1
    return counts


def summarize(events, bad):
    warns = [e for e in events if e["수준"] == "WARN"]
    errors = [ e["발생시각"][11:16] + " " +  e["위치"] for e in events if e["수준"] == "ERROR" ]
    avg = sum( e["신뢰도"] for e in warns  ) / len(warns)
    return {
        # "date": "2026-12-03", 
        "처리": len(events), 
        "깨진줄": bad,
        "WARN": len(warns), 
        "구역별": count_by(warns, "위치"),
        "유형별": count_by(warns, "유형"), 
        "평균신뢰도": round(avg, 2), 
        "장비오류": errors
        }

events, bad = parse_file(LOG)
summary = summarize(events, bad)
os.makedirs("reports", exist_ok=True)
with open("reports/log_summary_20261203.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
print(json.dumps(summary, ensure_ascii=False, indent=2))