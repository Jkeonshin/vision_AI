# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 실행 위치와 관계없이 workspace/data를 찾는다.
_data = _file.parents[2] / "data"
if not _data.is_dir():  # work만 따로 복사한 경우
    _data = _file.parents[1] / "data"

# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "events" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)
import shutil
if not Path("data").exists():
    shutil.copytree(_file.parents[1] / "inputs", "data")

# ■ 문제  이벤트 40건을 구역 설정으로 판정해 저장하고, 신뢰도 기준을 낮춰 다시 판정해 비교하라.
# ■ 데이터  data/config.json (구역별 risk, min_confidence), data/standard_events.csv
# ■ 판정 규칙 (위에서부터)
#    설정 없는 구역 → 설정없음 / 신뢰도 < 구역 기준 → 보류
#    구역 위험도 상 + 심각도 상 → 즉시경보 / 나머지 → 기록
# ■ 만들 함수  load_config, load_events(신뢰도 float), decide(event, config), run(events, config) → 판정별 건수
# ■ 저장  판정 칸을 더해 events/decisions.csv
# ■ 실험  A구역 기준 0.7, D구역 0.75로 낮춰 다시 run → 판정별 "전 → 후" 비교
# ■ 출력 예
#    즉시경보: 5건 → 7건 / 보류: 15건 → 7건
# ■ 보고  기준을 낮추면 무엇이 늘고 어떤 위험이 생기는지 주석 2줄로 적는다
#
# [힌트] 막히면 하나씩 보세요
#   • decide는 return을 위에서부터 차례로 - 조건 순서가 결과를 바꾼다
#   • run 안에서 e["판정"] = decide(e, config)로 칸을 추가
#   • 판정별 건수 딕셔너리를 0으로 미리 만들어 두면 편하다
#   • 실험 전 결과를 before 변수에 보관해 두고 비교
#   • 보류가 줄면 경보가 는다 → 오탐(잘못된 경보)도 늘 수 있다

import csv, json, os
CONFIG = "data/config.json"
EVENTS = "data/standard_events.csv"

# 여기에 코드를 작성하세요
def load_config(path):
  with open(path, "r", encoding="utf-8") as f:
      return json.load(f)

def load_events(path):
  with open(path, "r", encoding="utf-8") as f:
      rows = list(csv.DictReader(f))
  for r in rows:
      r["신뢰도"] = float(r["신뢰도"])
  return rows

#(이벤트 1건, 설정)
#판정 문자열 1개
def decide(event, config):
  info = config["zones"].get(event["위치"])
  if info is None:
    return "설정없음"
  if event["신뢰도"] < info["min_confidence"]:
    return "보류"
  if info["risk"] == "상" and event["심각도"] == "상":
    return "즉시경보"
  return "기록"

#(이벤트 전체, 설정)
#판정별 건수 딕셔너리
def run(events, config):
  counts = {"즉시경보": 0, "보류": 0, "설정없음": 0, "기록": 0}
  for e in events:
    e["판정"] = decide(e, config)
    counts[e["판정"]] += 1
  return counts

config = load_config("data/config.json")
events = load_events("data/standard_events.csv")
b = run(events, config)

with open(_output / "decisions.csv", "w", encoding="utf-8", newline="") as f:
  writer = csv.DictWriter(f, fieldnames=events[0].keys())
  writer.writeheader()
  writer.writerows(events)

alerts = [ e['발생시각'] + " " + e["위치"] + " " + e["유형"]  for e in events if e["판정"] == "즉시경보"]
print("즉시경보 : ", len(alerts), "건")

config["zones"]["A구역"]["min_confidence"] = 0.7
config["zones"]["D구역"]["min_confidence"] = 0.75
a = run(events, config)
print("전", b)
print("후", a)