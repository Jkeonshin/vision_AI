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

import json  # 딕셔너리를 JSON 문자열로 변환한다.
import os    # 입력 파일과 저장 폴더의 경로를 만든다.

LOG = "data/control_log.txt"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))  # 실습 파일과 보고서가 있는 폴더
ROOT = SCRIPT_DIR
if os.path.basename(ROOT) == "day09":             # Cursor 수업 폴더에서는 한 단계 위가 work다.
    ROOT = os.path.dirname(ROOT)


# ① 로그 한 줄을 공백으로 나눠 딕셔너리로 바꾼다.
def parse_line(line):
    date, time, level, zone, kind, score = line.split()  # 항목이 6개가 아니면 ValueError
    return {
        "발생시각": date + " " + time,
        "수준": level,
        "위치": zone,
        "유형": kind,
        "신뢰도": float(score)  # N/A처럼 숫자로 바꿀 수 없는 값도 ValueError
    }


# ② 빈 줄과 주석을 건너뛰고 정상 기록과 깨진 줄 수를 반환한다.
def parse_file(path):
    events = []
    bad = 0
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()  # 양쪽 공백과 줄바꿈을 지운다.
            if not line or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except ValueError:
                bad += 1  # 잘못된 줄만 세고 다음 줄을 계속 읽는다.
    return events, bad


# ③ key에 "위치"를 넣으면 구역별, "유형"을 넣으면 유형별로 센다.
def count_by(events, key):
    counts = {}
    for e in events:
        value = e[key]
        counts[value] = counts.get(value, 0) + 1  # 처음 본 항목은 0부터 시작한다.
    return counts


# ④ 경고 통계는 WARN만, 장비 오류는 ERROR만 골라 계산한다.
def summarize(events, bad):
    warns = [e for e in events if e["수준"] == "WARN"]
    scores = [e["신뢰도"] for e in warns]
    avg = round(sum(scores) / len(scores), 2) if scores else None  # 경고가 없으면 JSON의 null

    errors = []
    for e in events:
        if e["수준"] == "ERROR":
            hhmm = e["발생시각"][11:16]  # 날짜와 초를 빼고 시:분만 꺼낸다.
            errors.append(hhmm + " " + e["위치"])

    return {
        "처리": len(events),
        "깨진줄": bad,
        "WARN": len(warns),
        "구역별": count_by(warns, "위치"),
        "유형별": count_by(warns, "유형"),
        "평균신뢰도": avg,
        "장비오류": errors
    }


# ⑤ 화면에 출력한 JSON과 같은 내용을 파일에 저장한다.
if __name__ == "__main__":
    events, bad = parse_file(os.path.join(ROOT, LOG))
    summary = summarize(events, bad)
    text = json.dumps(summary, ensure_ascii=False, indent=2)  # 한글을 유지하고 두 칸씩 들여쓴다.
    print(text)

    folder = os.path.join(SCRIPT_DIR, "reports")
    os.makedirs(folder, exist_ok=True)  # 폴더가 없을 때만 만든다.
    path = os.path.join(folder, "log_summary_20261203.json")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
