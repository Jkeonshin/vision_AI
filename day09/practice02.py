# 12월 10일 실습 ② — 같은 이벤트 40건을 두 가지 기준으로 비교한다.
import csv, json, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if ROOT.name == "day09":  # Cursor에서는 work/day09 안에 이 파일을 둔다.
    ROOT = ROOT.parent
CONFIG = ROOT / "data/config.json"
EVENTS = ROOT / "data/standard_events.csv"
OUTPUT = ROOT / "events"
if ROOT.name == "work" and (ROOT.parent / "data").is_dir():
    OUTPUT = ROOT.parent / "data/events/day09/practice02"


def load_config(path):
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def load_events(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        events = list(csv.DictReader(f))
    for e in events:
        e["신뢰도"] = float(e["신뢰도"])  # CSV 문자열을 숫자로 바꿔 비교한다.
    return events


def decide(event, config):
    zone = config["zones"].get(event["위치"])
    if zone is None:  # 설정이 없으면 기준값을 읽을 수 없다.
        return "설정없음"
    if event["신뢰도"] < zone["min_confidence"]:  # 기준과 같으면 통과한다.
        return "보류"
    if zone["risk"] == "상" and event["심각도"] == "상":
        return "즉시경보"
    return "기록"


def run(events, config):
    counts = {"즉시경보": 0, "보류": 0, "설정없음": 0, "기록": 0}
    for e in events:
        e["판정"] = decide(e, config)  # 각 행에 판정 칸을 추가한다.
        counts[e["판정"]] += 1
    return counts


def main():
    config = load_config(CONFIG)
    events = load_events(EVENTS)
    before = run(events, config)

    # 두 번째 run이 판정 칸을 바꾸기 전에 원래 기준의 결과를 저장한다.
    os.makedirs(OUTPUT, exist_ok=True)
    with open(OUTPUT / "decisions.csv", "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=events[0].keys())
        writer.writeheader()
        writer.writerows(events)

    # 메모리에서만 기준을 바꾸므로 원본 config.json은 그대로 유지된다.
    config["zones"]["A구역"]["min_confidence"] = 0.70
    config["zones"]["D구역"]["min_confidence"] = 0.75
    after = run(events, config)

    for status in before:
        print(f"{status}: {before[status]}건 → {after[status]}건")

    # 기준을 낮추자 보류 8건 중 2건이 즉시경보로, 6건이 기록으로 바뀌었다.
    # 낮은 신뢰도의 이벤트도 경보로 처리하므로 오탐과 확인 업무가 늘 수 있다.


if __name__ == "__main__":
    main()
