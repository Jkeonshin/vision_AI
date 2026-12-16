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

# 기능 후보 [A] 작업자별 총 체류 시간 [B] 시간대별 위반 건수 [C] 위반 2건 이상 작업자 CSV 내보내기
# 1) prompt_log.md에 5요소 프롬프트  2) 의사코드 검토  3) 코드 받기  4) 줄마다 내 말로 주석
# 5) 검증 5단계 체크와 테스트  6) 리포트·보고에 반영  7) commit·push
# 아래 [10일차 추가] 자리에 새 함수를 넣으세요
import csv, json, os
from datetime import datetime

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_time(hhmm):
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

def check_entry(row, workers):
    """입장 한 건의 위반 유형 리스트"""
    info = workers.get(row["사번"])
    if info is None:
        return ["미등록"]
    found = []
    if row["구역"] not in info["허가구역"]:
        found.append("미허가구역")
    if not info["안전교육"]:
        found.append("교육미이수")
    if row["헬멧"] != "Y" or row["조끼"] != "Y":
        found.append("PPE미착용")
    return found

def check_stays(rows, config):
    """체류초과·퇴장누락 위반 리스트 (시각, 사번, 구역, 유형)"""
    inside, found = {}, []
    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif key in inside:
            t_in = inside.pop(key)
            minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
            if minutes > config["zones"][r["구역"]]["max_stay_min"]:
                found.append((t_in, r["사번"], r["구역"], "체류초과"))
    for key, t_in in inside.items():
        found.append((t_in, key[0], key[1], "퇴장누락"))
    return found

def analyze(rows, workers, config):
    found = []
    for r in rows:
        if r["방향"] == "IN":
            for kind in check_entry(r, workers):
                found.append((r["시각"], r["사번"], r["구역"], kind))
    found = found + check_stays(rows, config)
    result = []
    for t, wid, zone, kind in sorted(found):
        name = workers.get(wid, {}).get("이름", "미등록자")
        result.append({"시각": t, "사번": wid, "이름": name, "구역": zone, "유형": kind})
    return result

def count_by(items, key):
    counts = {}
    for it in items:
        counts[it[key]] = counts.get(it[key], 0) + 1
    return counts

def make_report(rows, violations):
    by_kind = count_by(violations, "유형")
    by_name = count_by(violations, "이름")
    top_kind = sorted(by_kind.items(), key=lambda kv: kv[1], reverse=True)[0]
    top_zone = sorted(count_by([v for v in violations if v["유형"] == top_kind[0]], "구역").items(),
                      key=lambda kv: kv[1], reverse=True)[0][0]
    repeat = [n for n, c in by_name.items() if c >= 3]
    entries = len([r for r in rows if r["방향"] == "IN"])
    lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다.",
             f"가장 많은 위반은 {top_kind[0]}({top_kind[1]}건)이며 {top_zone}에서 가장 많았습니다.",
             f"위반 3건 이상 작업자({', '.join(repeat)})는 면담과 교육이 필요합니다."]
    return {"date": "2026-12-03", "입장": entries, "위반": len(violations),
            "유형별": by_kind, "작업자별": by_name, "구역별": count_by(violations, "구역"),
            "보고": lines, "상세": violations}

# ===== [10일차 추가] =====
def total_stay_by_worker(rows, workers):
    """작업자별 총 체류 시간(분)을 많은 순으로 {이름: 분}"""
    inside, totals = {}, {}                          # inside: 아직 안 나간 사람 메모, totals: 이름별 합계
    for r in rows:
        key = (r["사번"], r["구역"])                  # 같은 사람이라도 구역별로 IN/OUT 짝을 맞춤
        if r["방향"] == "IN":
            inside[key] = r["시각"]                   # 들어간 시각을 적어 둠
        elif key in inside:                           # IN 기록이 있는 OUT만 계산 (짝 없는 OUT은 무시)
            t_in = inside.pop(key)                    # 들어간 시각을 꺼내고 메모에서 지움
            minutes = int((to_time(r["시각"]) - to_time(t_in)).total_seconds() // 60)  # 머문 분
            name = workers.get(r["사번"], {}).get("이름", r["사번"])  # 미등록자는 사번으로 표시
            totals[name] = totals.get(name, 0) + minutes             # 이름별로 분을 더함
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))  # 분이 많은 순으로 정렬

# ===== [10일차 추가 끝] =====

workers = load_json("data/workers.json")
config = load_json("data/config.json")
rows = load_access("data/access_log.csv")
violations = analyze(rows, workers, config)
report = make_report(rows, violations)

# [10일차 추가] 보고서에 작업자별 총 체류 시간을 넣음 (JSON 저장 전에 넣어야 파일에도 들어감)
stays = total_stay_by_worker(rows, workers)
report["체류시간"] = stays                                    # JSON에 {이름: 분} 저장
if stays:                                                     # 체류 기록이 있을 때만 보고 문장 추가
    top_name, top_min = list(stays.items())[0]                # 분이 많은 순이라 첫 번째가 가장 긴 사람
    report["보고"].append(f"총 체류 시간이 가장 긴 작업자는 {top_name}({top_min}분)입니다.")

folder = os.path.join("safety_note", "day09")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "access_report_20261203.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("유형별:", report["유형별"])
print("작업자별:", report["작업자별"])
print("구역별:", report["구역별"])
for v in violations[:5]:
    print(" ", v["시각"], v["이름"], v["구역"], v["유형"])
print("  ... 총", len(violations), "건")
print("[관리자 보고]")
for line in report["보고"]:
    print(" ", line)

# [10일차 추가] 작업자별 총 체류 시간 출력 (분이 많은 순)
print("[작업자별 총 체류 시간]")
for name, minutes in report["체류시간"].items():
    print(f"  {name}: {minutes}분")
