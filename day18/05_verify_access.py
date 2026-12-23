# 슬라이드 24. 실습 - 출입 기록 집계표 검산하기 (학생용)
#
# ■ 문제  이미 만들어진 출입 집계표와 Pandas 집계를 비교하고, 다른 곳이 있으면 원인을 찾아 맞춘다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - json.load, pd.read_csv(dtype)
#   - groupby(dropna=False), agg, sum
#   - fillna, isna, 딕셔너리 items, if문
#
# ■ 할 일
#   ① 집계표(access_summary.json)와 원본(access_log.csv) 읽기
#   ② 구역별 전체, 안전모 미착용, 미승인 건수를 Pandas로 계산
#   ③ 전체 건수를 비교해 몇 건이 차이 나는지 출력
#   ④ 구역이 빈 행을 찾아 원인을 확인하고 '구역 미입력'으로 채워 다시 계산
#   ⑤ 모든 구역의 세 항목이 일치하는지 출력
#
# ■ 출력 예
#   전체 건수: 집계표 40 / Pandas 38
#   차이: 2 건
#   구역이 빈 행: 2 건
#                 시각  구역 안전모
#   2026-10-21 09:16 NaN   X
#   2026-10-21 13:21 NaN   X
#   A구역: 전체 8 미착용 0 미승인 3 일치
#   B구역: 전체 10 미착용 3 미승인 1 일치
#   C구역: 전체 8 미착용 0 미승인 0 일치
#   구역 미입력: 전체 2 미착용 2 미승인 0 일치
#   출입구: 전체 12 미착용 3 미승인 0 일치
#   모두 일치: True / 합계: 40
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import pandas as pd

# 주어진 데이터 (출입 집계표와 그 원본 기록)
with open("data/access_summary.json", encoding="utf-8") as f:
    old = json.load(f)
df = pd.read_csv("data/access_log.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# 여기에 코드를 작성하세요

df["안전모_미착용_표시"] = (df["안전모"] == "X").astype(int)  # 안전모 미착용 행을 1로 표시한다.
df["미승인_표시"] = (df["출입승인"] == "미승인").astype(int)  # 출입 미승인 행을 1로 표시한다.
before = df.groupby("구역").agg(전체=("구역", "size"), 안전모_미착용=("안전모_미착용_표시", "sum"), 미승인=("미승인_표시", "sum"))  # 빈 구역을 제외하고 Pandas 집계를 만든다.
before_total = int(before["전체"].sum())  # 빈 구역을 제외한 Pandas 전체 건수를 계산한다.
old_total = int(old["전체 건수"])  # JSON 집계표의 전체 건수를 가져온다.
print(f"전체 건수: 집계표 {old_total} / Pandas {before_total}")  # 집계표와 현재 Pandas 건수를 비교해 출력한다.
print(f"차이: {old_total - before_total} 건")  # 두 전체 건수의 차이를 출력한다.
missing = df[df["구역"].isna()]  # 구역이 비어 있는 행만 찾는다.
print(f"구역이 빈 행: {len(missing)} 건")  # 구역이 빈 행의 개수를 출력한다.
print(missing[["시각", "구역", "안전모"]].to_string(index=False))  # 빈 행의 시각과 구역과 안전모 상태를 출력한다.
df["구역"] = df["구역"].fillna("구역 미입력")  # 빈 구역을 비교 가능한 이름으로 채운다.
after = df.groupby("구역", dropna=False).agg(전체=("구역", "size"), 안전모_미착용=("안전모_미착용_표시", "sum"), 미승인=("미승인_표시", "sum"))  # 구역명을 보정한 뒤 다시 집계한다.
all_match = True  # 모든 구역이 일치한다고 가정하고 비교를 시작한다.
for zone, expected in old["구역별"].items():  # JSON 집계표의 구역별 기준값을 하나씩 확인한다.
    if zone in after.index:  # 현재 Pandas 집계에 해당 구역이 있는지 확인한다.
        actual = after.loc[zone]  # 현재 구역의 Pandas 집계값을 가져온다.
        is_match = (int(actual["전체"]) == int(expected["전체"]) and int(actual["안전모_미착용"]) == int(expected["안전모 미착용"]) and int(actual["미승인"]) == int(expected["미승인"]))  # 세 항목이 모두 같은지 비교한다.
        print(f"{zone}: 전체 {int(actual['전체'])} 미착용 {int(actual['안전모_미착용'])} 미승인 {int(actual['미승인'])} {'일치' if is_match else '불일치'}")  # 현재 집계와 일치 여부를 출력한다.
    else:  # 집계에 없는 구역은 불일치로 처리한다.
        is_match = False  # 누락된 구역의 일치 여부를 거짓으로 정한다.
        print(f"{zone}: 집계 없음 불일치")  # 누락된 구역을 출력한다.
    all_match = all_match and is_match  # 지금까지 모든 구역의 일치 여부를 누적한다.
print(f"모두 일치: {all_match} / 합계: {int(after['전체'].sum())}")  # 최종 일치 여부와 보정 후 합계를 출력한다.




