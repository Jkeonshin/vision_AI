import random, csv
from datetime import timedelta
from pathlib import Path

FIELDS = ["발생시각", "위치", "유형", "점수"]

def make_events(n, start, seed=None):
    rng = random.Random(seed)
    events = []
    for _ in range(n):
        start += timedelta(minutes=rng.randint(3, 20))
        kind = rng.choice(["헬멧미착용", "조끼미착용", "위험구역침범", "정상"])
        score = rng.randint(0, 40) if kind == "정상" else rng.randint(50, 100)
        zone = rng.choice(["A구역", "B구역", "C구역"])
        events.append(dict(zip(FIELDS, [start.strftime("%Y-%m-%d %H:%M"), zone, kind, score])))
    return events

def save_events(path, events, mode="a"):
    path = Path(path)
    first = mode == "w" or not path.exists() or not path.stat().st_size
    with path.open(mode, newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if first:
            writer.writeheader()
        writer.writerows(events)

def load_events(path):
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_int(text):
    try:
        return int(text)
    except (ValueError, TypeError):
        return None

def count_by(events, key, skip=None):
    counts = {}
    for e in events:
        value = e[key]
        if value != skip:
            counts[value] = counts.get(value, 0) + 1
    return counts

def daily_summary(events):
    valid = [e for e in events if to_int(e["점수"]) is not None]
    violations = [e for e in events if e["유형"] != "정상"]
    return {"총":len(events), "위반":len(violations), "위치별":count_by(events,"위치"),
            "유형별":count_by(events,"유형","정상"),
            "평균":round(sum(int(e["점수"]) for e in valid)/len(valid), 1) if valid else None,
            "최고위험":max(valid, key=lambda e:int(e["점수"]), default=None)}

if __name__ == "__main__":
    assert to_int("abc") is None and daily_summary([])["총"] == 0
    print("빈 목록과 점수 변환 검사 통과")
