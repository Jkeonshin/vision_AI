# ■ 문제  작업자 교육·자격 이수 기록으로 만료·임박을 판정해 화면에 출력하고,
#         조치가 필요한 것만 CSV와 게시용 알림문으로 저장하는 도구를 AI와 함께 만들어라.
# ■ 데이터  data/certs.csv : 사번, 이름, 교육명, 이수일(YYYY-MM-DD), 유효일수
# ■ 규칙  만료일 = 이수일 + 유효일수 / 오늘 = 2026-12-11
#         남은 일수 <= 0 → 만료, 1~30 → 임박, 나머지 → 정상
#         30일은 임박, 0일은 만료, 교육마다 한 줄
# ■ 순서  ① prompt_cert.md 5요소 채우기 → ② 의사코드 받고 검토 → ③ 코드 받기
#         ④ 아래에 붙여 넣고 줄마다 내 말로 주석 → ⑤ 출력 예와 비교

# ===== AI로 만든 코드 - 줄마다 내 말로 주석 =====
import csv  # 교육 기록과 알림표를 읽고 쓰려고 가져온다
import os  # 이 파일 위치와 알림 폴더를 만들려고 가져온다
from datetime import datetime, timedelta  # 이수일에 유효일수를 더하고 오늘과 비교하려고 가져온다


def load_certs(path):
    with open(path, "r", encoding="utf-8") as f:  # 한글 이름이 깨지지 않게 교육 CSV를 연다
        rows = list(csv.DictReader(f))  # 헤더를 키로 해서 한 줄씩 딕셔너리로 만든다
    for row in rows:  # 유효일수로 날짜를 더하려면 글자가 아니라 숫자여야 한다
        row["유효일수"] = int(row["유효일수"])  # "90" 같은 문자열을 정수 90으로 바꾼다
    return rows  # 교육마다 한 줄인 리스트를 돌려준다


def judge_cert(row, today):
    done = datetime.strptime(row["이수일"], "%Y-%m-%d")  # 이수일 글자를 날짜로 바꾼다
    expiry = done + timedelta(days=row["유효일수"])  # 만료일은 이수일에 유효일수를 더한 날이다
    left = (expiry - today).days  # 오늘을 빼 남은 일수를 구한다. 지났으면 음수다
    if left <= 0:  # 0일도 만료다. 지난 날도 만료다
        status = "만료"
    elif left <= 30:  # 1일부터 30일까지는 임박이다. 30일을 포함한다
        status = "임박"
    else:  # 31일 이상은 아직 손댈 필요가 없다
        status = "정상"
    return {"사번": row["사번"], "이름": row["이름"], "교육명": row["교육명"],
            "만료일": expiry.strftime("%Y-%m-%d"), "남은일수": left, "상태": status}  # 화면과 저장에 쓸 판정 결과를 돌려준다


def sort_by_remaining(records):
    return sorted(records, key=lambda record: record["남은일수"])  # 더 지난 교육이 위로 오도록 남은 일수가 작은 순으로 정렬한다


def save_alerts(records, folder):
    needed = [record for record in records if record["상태"] != "정상"]  # 정상은 조치가 필요 없어서 빼 둔다
    os.makedirs(folder, exist_ok=True)  # 알림 폴더가 없으면 만든다
    fields = ["사번", "이름", "교육명", "만료일", "남은일수", "상태"]  # 표에 남길 열 순서
    with open(os.path.join(folder, "cert_alerts.csv"), "w", encoding="utf-8", newline="") as f:  # 한글이 깨지지 않게 알림표를 연다
        writer = csv.DictWriter(f, fieldnames=fields)  # 정해 둔 열만 쓴다
        writer.writeheader()  # 첫 줄에 열 이름을 적는다
        writer.writerows(needed)  # 만료와 임박을 남은 일수 순으로 적는다
    lines = ["[교육·자격 만료 알림] 2026-12-11 기준"]  # 알림문 제목
    for record in needed:  # 교육마다 알림 한 줄을 만든다
        if record["남은일수"] < 0:  # 이미 지난 교육은 지난 날수로 적는다
            detail = f"{-record['남은일수']}일 지남 → 해당 작업 투입 금지"
        elif record["남은일수"] == 0:  # 오늘이 만료일이면 당일 만료로 적는다
            detail = "오늘 만료 → 해당 작업 투입 금지"
        else:  # 1일에서 30일이 남은 교육은 남은 날수로 적는다
            detail = f"{record['남은일수']}일 남음 → 갱신 필요"
        lines.append(f"- {record['이름']}({record['사번']}) {record['교육명']} : {detail}")  # 이름, 사번, 교육명을 한 줄로 붙인다
    with open(os.path.join(folder, "notice_20261211.txt"), "w", encoding="utf-8") as f:  # 게시문에 한글이 남도록 파일을 연다
        f.write("\n".join(lines) + "\n")  # 제목과 교육별 줄을 저장한다
    return len(needed)  # 저장한 만료·임박 건수를 돌려준다


def main():
    today = datetime(2026, 12, 11)  # 판정 기준일을 과제에서 정한 오늘로 고정한다
    base = os.path.dirname(os.path.abspath(__file__))  # 실행 폴더가 달라도 이 파일 옆을 기준으로 삼는다
    rows = load_certs(os.path.join(base, "data", "certs.csv"))  # 교육 이수 기록을 읽는다
    judged = [judge_cert(row, today) for row in rows]  # 교육마다 만료일과 상태를 매긴다. 두 교육을 한 줄로 합치지 않는다
    ordered = sort_by_remaining(judged)  # 남은 일수가 적은 교육부터 보여 주려고 정렬한다
    for record in ordered:  # 정상까지 포함해 화면에는 전부 찍는다
        print(f"{record['상태']} {record['이름']} {record['교육명']} 만료일 {record['만료일']} 남은 {record['남은일수']} 일")
    counts = {}  # 만료, 임박, 정상 건수를 담는다
    for record in ordered:  # 정렬된 순서라 만료가 먼저 집계된다
        counts[record["상태"]] = counts.get(record["상태"], 0) + 1  # 그 상태 건수를 1 올린다
    print("상태별:", counts)  # 상태별 건수를 보여 준다
    saved = save_alerts(ordered, os.path.join(base, "alerts"))  # 만료와 임박만 CSV와 알림문으로 저장한다
    print(f"저장: alerts/cert_alerts.csv {saved} 건 / alerts/notice_20261211.txt")  # 저장 건수와 파일 이름을 보여 준다
    with open(os.path.join(base, "alerts", "notice_20261211.txt"), "r", encoding="utf-8") as f:  # 방금 저장한 알림문을 다시 읽는다
        print(f.read(), end="")  # 제목과 첫 만료 줄이 출력 예와 같은지 보여 준다


if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 판정을 돌린다
    main()
# ===== AI 코드 끝 =====
