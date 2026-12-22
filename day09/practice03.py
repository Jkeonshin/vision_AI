# 9일차 실습 ③ — 사번과 구역을 기준으로 입장과 퇴장을 연결한다.
import csv
import json
from datetime import datetime
from pathlib import Path

# Cursor에서 어느 폴더를 열어도 work/day09/data를 기준으로 읽는다.
DATA = Path(__file__).resolve().parent / "data"
ACCESS = DATA / "access_log.csv"
CONFIG = DATA / "config.json"


def to_time(hhmm):
    # 시각을 같은 날짜의 datetime으로 바꿔 시간 차이를 계산한다.
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")


def calc_stays(rows):
    inside = {}  # 아직 짝이 없는 입장 기록
    stays = []   # 입장과 퇴장이 모두 있는 기록

    for row in rows:
        key = (row["사번"], row["구역"])  # 같은 사람도 구역이 다르면 따로 기록한다.

        if row["방향"] == "IN":
            inside[key] = row["시각"]
        elif row["방향"] == "OUT" and key in inside:
            start = inside.pop(key)  # 입장 시각을 꺼내면서 현재 명단에서 지운다.
            end = row["시각"]
            minutes = int((to_time(end) - to_time(start)).total_seconds() // 60)
            stays.append({
                "사번": key[0], "구역": key[1],
                "입장": start, "퇴장": end, "분": minutes
            })

    # 끝까지 퇴장 기록이 없으면 체류 시간을 임의로 계산하지 않는다.
    not_out = []
    for (worker, zone), start in inside.items():
        not_out.append({"사번": worker, "구역": zone, "입장": start})

    return stays, not_out


def main():
    with open(ACCESS, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    with open(CONFIG, encoding="utf-8-sig") as f:
        config = json.load(f)

    stays, not_out = calc_stays(rows)
    over = 0
    for s in stays:
        limit = config["zones"][s["구역"]]["max_stay_min"]
        mark = ""
        if s["분"] > limit:  # 기준과 같으면 초과가 아니다.
            over += 1
            mark = f"  ← 초과 (기준 {limit}분)"
        print(f"{s['사번']} {s['구역']} {s['입장']}~{s['퇴장']} {s['분']}분{mark}")

    print("체류 초과:", over, "건")
    print("퇴장 기록 없음:", not_out)


if __name__ == "__main__":
    main()
