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
# 기능 B. 시간대별 위반 건수와 가장 많은 시간대 보고 문장.
# 검증: 시그니처는 count_by_hour(violations), peak_hour(violations)다.
# 검증: 의존성은 표준 라이브러리만 쓰고, 여기에는 import가 없다.
# 검증: 핵심 로직은 시각 앞 두 글자를 정수 시로 세고, 8·9·10 순으로 정렬한다.
# 검증: 적합성은 리포트 키와 관리자 보고 한 줄에 같은 결과를 넣는다.
# 검증: 예외는 위반이 없으면 가장 많은 시를 고르지 않고 (None, 0)을 돌려준다.


def count_by_hour(violations):
    counts = {}  # 시별 위반 건수를 담을 딕셔너리를 만든다
    for violation in violations:  # 위반을 한 건씩 본다
        hour = int(violation["시각"][:2])  # "08:10"의 앞 두 글자를 정수 8로 만든다. 한 글자면 10시가 1이 된다
        counts[hour] = counts.get(hour, 0) + 1  # 그 시가 처음이면 0에서 시작해 1을 더한다
    return dict(sorted(counts.items()))  # 정수 키라 7, 8, 9처럼 이른 시부터 정렬된다


def peak_hour(violations):
    counts = count_by_hour(violations)  # 시간대별 건수를 다시 구한다
    if not counts:  # 위반이 없으면 가장 많은 시간대를 정할 수 없다
        return None, 0
    hour = max(counts, key=counts.get)  # 건수가 가장 큰 시를 고른다. 같으면 먼저 나온 시다
    return hour, counts[hour]  # 그 시와 건수를 함께 돌려준다


def peak_hour_sentence(violations):
    hour, count = peak_hour(violations)  # 보고 문장에 넣을 시와 건수를 구한다
    if hour is None:  # 위반이 없으면 순찰을 늘릴 시간대를 적을 수 없다
        return "위반이 없어 시간대별 순찰을 늘릴 곳이 없습니다."
    return f"위반이 가장 많은 시간대는 {hour}시 {count}건으로, 이 시간 순찰을 늘려야 합니다."  # 관리자가 바로 읽을 문장으로 만든다

# ===== [10일차 추가 끝] =====

base = os.path.dirname(os.path.abspath(__file__))  # 실행 위치가 workspace여도 이 파일 옆 폴더를 기준으로 삼는다
workers = load_json(os.path.join(base, "data", "workers.json"))  # 분석기 폴더의 작업자 파일을 연다
config = load_json(os.path.join(base, "data", "config.json"))  # 분석기 폴더의 구역 설정을 연다
rows = load_access(os.path.join(base, "data", "access_log.csv"))  # 분석기 폴더의 출입 기록을 연다
violations = analyze(rows, workers, config)
report = make_report(rows, violations)
report["시간대별"] = count_by_hour(violations)  # 리포트에 시간대별 건수를 키로 남긴다
report["보고"].append(peak_hour_sentence(violations))  # 관리자 보고 목록 끝에 순찰 문장을 한 줄 더한다

folder = os.path.join(base, "safety_note", "day09")  # 리포트도 분석기 폴더 안에 저장한다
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
assert report["시간대별"] == {7: 1, 8: 7, 9: 4, 10: 2, 11: 2, 12: 2}, "정상: 예시와 같은 시간대별 건수"  # 실제 출입이 예시 건수와 같은지 확인한다
assert peak_hour(violations) == (8, 7), "정상: 가장 많은 시간대는 8시 7건"  # 최다 시간대 함수 결과를 확인한다
assert list(count_by_hour([{"시각": "10:00"}, {"시각": "09:00"}])) == [9, 10], "경계: 9시가 10시보다 앞"  # 문자열 정렬이면 10이 9보다 앞이므로 정수 정렬을 확인한다
assert peak_hour([]) == (None, 0), "엣지: 위반이 없으면 None, 0"  # 빈 목록에서 max가 터지지 않는지 확인한다
hour_text = ", ".join(f"{hour}: {count}" for hour, count in report["시간대별"].items())  # 7: 1, 8: 7처럼 이어 붙인다
print("시간대별:", hour_text)  # 시 오름차순 건수를 한 줄로 보여 준다
print(report["보고"][-1])  # 방금 더한 가장 많은 시간대 문장을 보여 준다
