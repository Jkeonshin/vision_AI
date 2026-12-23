#종합실습 4

# practice_student/09_order_matters.py 파일의 '할 일'을 순서대로 푸는 코드를
# '여기에 코드를 작성하세요' 아래에 작성해 줘.

# ■ 목표

# 같은 정리 작업을 순서만 바꿔 실행하고, 최종 행 수가 달라지는 이유를 기록으로 설명한다.

# ■ 입력 설명

# events_raw.csv의 열은 이벤트ID, 발생시각, 구역, 유형, 작업자번호, 신뢰도, 사진이다.
# 작업자번호는 앞자리 0이 있는 글자다.
# 발생시각에는 모양이 다른 시각, 잘못된 날짜, 빈칸이 섞여 있다.
# 구역에는 공백과 영문 대소문자가 다르게 입력된 값이 있다.
# 유형에는 띄어쓰기가 다르게 입력된 값이 있다.

# ■ 주어진 데이터

# import pandas as pd

# raw = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# ■ 사용할 것

# - 함수를 리스트에 담기
# - 이중 for문
# - str.replace, str.upper
# - duplicated, drop_duplicates
# - pd.to_datetime, notna
# - df.copy, df.loc
# - set, sorted
# - 이벤트ID 비교
# - 기본적인 def, return, len, print, 리스트, 딕셔너리

# ■ 할 일

# ① 정리 함수 3개 만들기

# - unify(df) : 표기 통일
#   구역의 공백을 제거하고 영문을 대문자로 통일하기
#   '안전모미착용'을 '안전모 미착용'으로 통일하기

# - dedup(df) : 완전히 같은 행 제거
#   모든 열의 값이 동일한 중복 행은 처음 것만 남기기

# - drop_time(df) : 시각 없는 행 빼기
#   발생시각을 날짜와 시간 자료형으로 변환하기
#   잘못된 날짜와 빈칸은 NaT로 처리하기
#   notna()를 사용하여 정상적인 시각이 있는 행만 남기기

# ② 처리 순서를 다르게 하여 각각 실행하기

# - 순서 A : 표기 통일 → 중복 제거 → 시각 없는 행 제거
#   [unify, dedup, drop_time]

# - 순서 B : 중복 제거 → 표기 통일 → 시각 없는 행 제거
#   [dedup, unify, drop_time]

# - 함수를 리스트에 담고 이중 for문을 사용하여 실행하기
# - 두 순서 모두 raw.copy()를 사용하여 동일한 원본에서 시작하기

# ③ 단계마다 남은 행 수 출력하기

# - 처음 원본 행 수 출력
# - 각 함수 실행 후 남은 행 수 출력
# - step.__name__을 사용하여 함수 이름 출력
# - 출력 예처럼 화살표를 사용하여 한 줄로 출력하기

# ④ 두 결과에서 남은 이벤트ID의 중복을 찾아 무엇이 남았는지 출력하기

# - 순서 A에 남은 중복 이벤트ID 찾기
# - 순서 B에 남은 중복 이벤트ID 찾기
# - set과 sorted를 사용하여 중복 ID를 정렬해서 출력하기
# - 원본 데이터에서 E0009의 구역 값을 찾아 리스트로 출력하기
# - 구역 값의 뒤쪽 공백이 보이도록 원본 그대로 출력하기

# ⑤ 어떤 순서를 써야 하는지와 이유를 한 줄로 출력하기

# - 표기 통일을 먼저 해야 하는 이유 설명하기
# - 'A구역'과 'A구역 '의 차이를 예로 들어 설명하기
# - 순서 A와 순서 B의 최종 행 수가 달라지는 이유를 주석으로 설명하기

# ■ 힌트

# - 함수도 리스트에 넣을 수 있다 : [unify, dedup]
# - 함수 이름 : step.__name__
# - 매번 원본에서 시작 : raw.copy()
# - 발생시각 변환 : pd.to_datetime(errors="coerce", format="mixed")
# - 정상적인 시각 확인 : notna()
# - 완전히 동일한 중복 행 제거 : drop_duplicates()
# - 중복 이벤트ID 확인 : duplicated()
# - 중복 ID 정리 : set(), sorted()
# - 한 줄로 이어서 출력 : print(end="")
# - 행 수만 보면 차이의 이유를 알 수 없으므로 원본 이벤트ID와 구역 값을 비교하기

# ■ 출력 예 (정답 코드 실행 결과)

# 순서 A: 128 → unify 128 → dedup 120 → drop_time 117
# 순서 B: 128 → dedup 123 → unify 123 → drop_time 120
# 순서 A에 남은 중복 ID: []
# 순서 B에 남은 중복 ID: ['E0009', 'E0080', 'E0107']
# E0009의 원래 구역 값: ['A구역', 'A구역 ']
# 정리: 표기를 먼저 통일해야 'A구역'과 'A구역 '을 같은 값으로 보고 중복을 찾는다.

# ■ 작성 조건

# 조건 1. 위에서 제시한 문법과 배운 기초 문법 범위에서만 작성해 줘.
# 조건 2. 추가 라이브러리나 복잡한 고급 문법은 사용하지 마.
# 조건 3. 출력 결과는 위의 출력 예와 동일한 모양으로 작성해 줘.
# 조건 4. 작성한 코드를 직접 실행하고 출력 예와 일치하는지 검증해 줘.

import pandas as pd

raw = pd.read_csv("/Users/jongkeonshin/workspace/work/day16/data/events_raw.csv",
                  encoding="utf-8-sig", dtype={"작업자번호": str})
def unify(df):
    df["구역"] = df["구역"].str.replace(" ", "").str.upper()          # 'A구역 '과 'a구역' 모두 'A구역'이 돼요.
    df.loc[df["유형"] == "안전모미착용", "유형"] = "안전모 미착용"     # 띄어쓰기가 다른 유형도 같게 맞춰요.
    return df


def dedup(df):
    return df.drop_duplicates(keep="first").copy()                 # 모든 열이 같을 때만 첫 행을 남겨요.


def drop_time(df):
    df["발생시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
    return df.loc[df["발생시각"].notna()].copy()                    # 시각으로 바꿀 수 없는 3행을 제외해요.


orders = {"A": [unify, dedup, drop_time],
          "B": [dedup, unify, drop_time]}
results = {}

for name in orders:
    df = raw.copy()                                               # A와 B 모두 원본 128행에서 시작해요.
    print(f"순서 {name}: {len(df)}", end="")
    for step in orders[name]:
        df = step(df)                                             # 앞 단계의 결과를 다음 함수에 넘겨요.
        print(f" → {step.__name__} {len(df)}", end="")
    print()
    results[name] = df

for name in results:
    df = results[name]
    duplicate = df["이벤트ID"].duplicated()                        # 같은 ID가 두 번째로 나오면 True예요.
    ids = sorted(set(df.loc[duplicate, "이벤트ID"]))                # 반복된 ID는 한 번씩만 정렬해요.
    print(f"순서 {name}에 남은 중복 ID:", ids)

zones = list(raw.loc[raw["이벤트ID"] == "E0009", "구역"])           # 원본에서 꺼내야 뒤쪽 공백이 보여요.
print("E0009의 원래 구역 값:", zones)

# A는 표기를 먼저 맞춰 중복 8행과 시각이 없는 3행을 빼니 128 - 8 - 3 = 117행이에요.
# B는 표기가 달라 중복 5행만 찾아요. 표기를 맞춘 뒤 다시 중복을 제거하지 않아 128 - 5 - 3 = 120행이에요.
print("정리: 표기를 먼저 통일해야 'A구역'과 'A구역 '을 같은 값으로 보고 중복을 찾는다.")
