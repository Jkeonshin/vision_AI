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

# 교육·자격 만료 알림기
# 실행: code/ 폴더에서 python3 1211/practice04.py
import csv                                   # CSV 읽기/쓰기 (표준 라이브러리)
from datetime import date, timedelta         # date: 날짜 값, timedelta: 날짜에 더하고 빼는 "기간"
from pathlib import Path                     # 경로를 운영체제에 맞게 이어 붙이기 위해 사용

# [리뷰] 실행 위치(cwd)가 달라도 같은 파일을 찾도록 이 파일 위치를 기준으로 code/ 폴더를 잡는다
#        ("data/..." 같은 상대경로는 실행 위치에 따라 FileNotFoundError가 남)
BASE = Path.cwd()   # practice04.py → 1211/ → code/
BASE_DATE = date(2026, 12, 11)                   # 기준일 고정: 실행한 날짜와 상관없이 결과가 항상 같게 하려고
FIELDS = ["사번", "이름", "교육명", "이수일", "유효일수"]   # 원본 CSV의 다섯 열 (저장할 때 열 순서로 사용)
EXTRA = ["만료일", "남은일수", "상태"]                     # 판정하면서 추가되는 세 열


def load_records(path):
    """CSV에서 교육 기록 목록을 읽는다 (이수일은 날짜, 유효일수는 정수로 변환)"""
    records = []                                                    # 읽은 기록을 모을 빈 리스트
    # [리뷰] utf-8-sig: Excel에서 저장해 BOM이 붙은 파일도 첫 열 이름이 "﻿사번"으로 깨지지 않게 읽음
    # [리뷰] newline="": csv 모듈 권장 방식. 줄바꿈을 csv가 직접 처리하게 해서 빈 줄이 끼는 문제를 막음
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):                               # 첫 줄(헤더)을 키로 한 딕셔너리를 한 줄씩 받음
            # [리뷰] CSV 값은 전부 문자열이므로, 계산에 쓰려면 날짜와 정수로 바꿔야 함
            row["이수일"] = date.fromisoformat(row["이수일"])         # "2026-08-20" → date(2026, 8, 20)
            row["유효일수"] = int(row["유효일수"])                    # "90" → 90
            records.append(row)                                     # 변환한 기록을 목록에 추가
    # [리뷰] 형식이 틀린 줄(날짜 오타, 숫자 아님)이 있으면 ValueError로 멈춤 → 깨진 줄을 건너뛸지는 추후 결정 필요
    return records


def evaluate_record(record, base_date):
    """기록 한 건에 만료일, 남은일수, 상태를 추가한 새 딕셔너리를 반환"""
    # 만료일 = 이수일 + 유효일수. 날짜에 숫자를 바로 더할 수 없어서 timedelta(일 수)로 바꿔 더함
    expire = record["이수일"] + timedelta(days=record["유효일수"])
    # 남은 일수 = 만료일 - 기준일. 날짜끼리 빼면 timedelta가 나오므로 .days로 정수 일 수만 꺼냄
    remain = (expire - base_date).days
    if remain < 0:                  # 만료일이 기준일보다 앞 → 이미 지남
        status = "만료"
    elif remain <= 30:              # 여기 오면 이미 0 이상이므로 0~30일 (양 끝 포함) → 임박
        status = "임박"
    else:                           # 31일 이상 → 정상
        status = "정상"
    # [리뷰] result = record로 하면 같은 딕셔너리를 가리켜서 원본까지 바뀜 → dict()로 복사본을 만들어 원본 보존
    result = dict(record)
    result["만료일"] = expire       # 계산한 세 값을 복사본에 추가
    result["남은일수"] = remain
    result["상태"] = status
    return result


def summarize_records(records):
    """상태별 건수 {'만료': n, '임박': n, '정상': n}"""
    # [리뷰] 세 상태를 0으로 먼저 만들어 두면 0건인 상태도 결과에 보이고, 출력 순서도 항상 만료→임박→정상
    counts = {"만료": 0, "임박": 0, "정상": 0}
    for r in records:
        counts[r["상태"]] += 1      # 그 기록의 상태 칸을 1 늘림
    return counts


def notice_line(r):
    """조치 대상 한 건의 안내 문장"""
    head = f"{r['이름']}({r['사번']}) {r['교육명']}: "          # 공통 앞부분: 누가, 어떤 교육
    if r["상태"] == "만료":
        # 남은 일수가 음수(-23)이므로 부호를 바꿔 "23일 지남"으로 표시
        return head + f"{-r['남은일수']}일 지남 → 해당 작업 투입 금지"
    if r["남은일수"] == 0:                                       # 0일은 "0일 남음" 대신 "오늘 만료"로 표현 (요구사항)
        return head + "오늘 만료 → 오늘 중 재교육 이수, 미이수 시 내일부터 투입 금지"
    # 나머지는 임박 1~30일 (정상 기록은 save_alerts에서 이미 걸러져 여기 오지 않음)
    return head + f"{r['남은일수']}일 남음 → 만료 전 재교육 일정 등록"


def save_alerts(records, base_date, output_dir):
    """만료·임박 기록을 CSV와 알림문으로 저장하고 (CSV 경로, 알림문 경로, 조치 대상 건수)를 반환"""
    # 조치 대상 = 만료·임박만. records가 이미 정렬돼 있어서 거른 결과도 같은 순서를 유지함
    targets = [r for r in records if r["상태"] in ("만료", "임박")]
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)              # alerts/ 폴더가 없으면 만들고, 있으면 그냥 넘어감

    # ----- 1) 조치 대상 CSV -----
    csv_path = out / "cert_alerts.csv"
    # [리뷰] utf-8-sig로 쓰면 파일 앞에 BOM이 붙어 한글 Excel에서 열어도 글자가 깨지지 않음
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDS + EXTRA)                  # 헤더: 원래 5열 + 추가 3열
        for r in targets:
            # 열 순서를 FIELDS + EXTRA로 고정해서 씀 (date 값은 자동으로 "2026-11-18" 글자로 저장됨)
            writer.writerow([r[k] for k in FIELDS + EXTRA])

    # ----- 2) 관리자 알림문 -----
    expired = [r for r in targets if r["상태"] == "만료"]   # 만료 "교육 건수"용
    soon = [r for r in targets if r["상태"] == "임박"]      # 임박 건수용
    # [리뷰] 직원 수는 사번 기준으로 센다. 한 직원의 교육 2건이 만료돼도 딕셔너리 키가 같아 1명으로 셈
    #        (이름 기준이면 동명이인 김안전 W001/W011이 한 명으로 합쳐지는 문제가 생김)
    expired_people = {}                                  # 사번 → 이름
    for r in expired:
        expired_people[r["사번"]] = r["이름"]
    lines = [notice_line(r) for r in targets]            # 조치 대상마다 안내 문장 한 줄
    if expired_people:                                   # 만료 직원이 있을 때의 보고 문장
        names = ", ".join(f"{name}({wid})" for wid, name in expired_people.items())   # "서보건(W010), ..."
        lines.append(f"[관리자 보고] 기준일 {base_date} 만료 교육 {len(expired)}건, 직원 {len(expired_people)}명"
                     f"({names})은 재교육 이수 전까지 해당 작업에 투입하지 마십시오. "
                     f"임박 {len(soon)}건은 만료 전 재교육 일정을 등록해 주십시오.")
    else:                                                # 만료가 0건이면 이름 목록이 비므로 다른 문장 사용
        lines.append(f"[관리자 보고] 기준일 {base_date} 만료된 교육은 없습니다. 임박 {len(soon)}건은 재교육 일정을 등록해 주십시오.")

    # 파일 이름에 기준일을 넣어(notice_20261211.txt) 날짜별 알림문이 서로 덮어쓰지 않게 함
    notice_path = out / f"notice_{base_date:%Y%m%d}.txt"
    with open(notice_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")                 # 한 줄에 하나씩, 마지막 줄 끝에도 줄바꿈
    # [리뷰] 같은 날 다시 실행하면 두 파일 모두 덮어씀 (이전 결과는 남지 않음)
    return csv_path, notice_path, len(targets)


# ===== 실행 부분 =====
records = load_records(BASE / "data" / "certs.csv")                        # 1) CSV 읽기
# 2) 한 건씩 판정한 뒤 남은 일수가 적은 순(급한 순)으로 정렬. 남은 일수가 같으면 CSV 순서를 유지함
evaluated = sorted([evaluate_record(r, BASE_DATE) for r in records], key=lambda r: r["남은일수"])
for r in evaluated:                                                         # 3) 전체 기록을 한 줄씩 출력
    print(f"{r['상태']} | {r['이름']}({r['사번']}) | {r['교육명']} | 만료일 {r['만료일']} | 남은 일수 {r['남은일수']}일")
print("상태별:", summarize_records(evaluated))                             # 4) 상태별 건수 (실제 계산값)
csv_path, notice_path, count = save_alerts(evaluated, BASE_DATE, BASE / "alerts")   # 5) 저장
# 출력은 code/ 기준 상대경로로 짧게 보여 줌 (alerts/cert_alerts.csv)
print(f"저장: {csv_path.relative_to(BASE)} ({count}건), {notice_path.relative_to(BASE)}")
