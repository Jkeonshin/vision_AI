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

# ■ 문제  출입 기록으로 체류 시간을 구하고, 구역별 최대 체류 시간을 넘은 건과 퇴장 기록이 없는 건을 찾아라.
# ■ 데이터  data/access_log.csv (시각, 사번, 구역, 방향 IN/OUT, 헬멧, 조끼)
#           data/config.json 의 zones → max_stay_min
# ■ 만들 함수
#    ① to_time("08:30") → 2026-12-03 08:30 datetime
#    ② calc_stays(rows) → (체류 목록, 아직 안 나간 목록)
#       (사번, 구역)을 키로 IN 시각을 기억해 두었다가 OUT이 오면 짝짓기
# ■ 출력 예 (일부)
#      W001 A구역 07:58~08:30 32분  ← 초과 (기준 30분)
#    체류 초과: 6 건
#    퇴장 기록 없음: [{'사번': 'W003', '구역': 'D구역', '입장': '11:05'}, ...]
#
# [힌트] 막히면 하나씩 보세요
#   • inside = {} 에 (사번, 구역) 튜플을 키로 IN 시각 저장
#   • OUT이 오면 inside.pop(key)로 꺼내면서 지운다
#   • 분 = (퇴장 - 입장).total_seconds() // 60
#   • 반복이 끝나고 inside에 남은 것 = 퇴장 기록 없음
#   • 기준 → config["zones"][구역]["max_stay_min"]

import csv, json
from datetime import datetime
ACCESS = "data/access_log.csv"
CONFIG = "data/config.json"

# 여기에 코드를 작성하세요
def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_time(hhmm):
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

def calc_stays(rows):
  inside = {} #지금 안에 있는사람
  stays = [] #짝이 맞는 기록
  for r in rows:
    key = (r["사번"], r["구역"])
    if r["방향"] == "IN":
      inside[key] = r["시각"]
    elif r["방향"] == "OUT":
      t_in = inside.pop(key) #.pop(key) 해당하는 key값을 제거 
      minutes = int((to_time(r["시각"]) - to_time(t_in)).total_seconds() // 60)
      stays.append({
        "사번": r["사번"],
        "구역": r["구역"],
        "입장": t_in,
        "퇴장": r["시각"],
        "분": minutes
      })
  not_out = [ {"사번":k[0],"구역":k[1], "입장":v}  for k, v in inside.items()  ]   
  return stays, not_out

with open("data/config.json", "r", encoding="utf-8") as f:
  config = json.load(f)
rows = load_access("data/access_log.csv")
stays, not_out = calc_stays(rows)

#print(stays, not_out)
over = []
for s in stays:
    limit = config["zones"][s["구역"]]["max_stay_min"]
    mark = ""
    if s["분"] > limit:
        mark = f"  ← 초과 (기준 {limit}분)"
        over.append(s)
    print(f"  {s['사번']} {s['구역']} {s['입장']}~{s['퇴장']} {s['분']}분{mark}")
print("체류 초과:", len(over), "건")
print("퇴장 기록 없음:", not_out)