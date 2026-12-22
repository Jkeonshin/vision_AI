#종합실습 5

# practice_student/clean_events.py 파일의 '할 일'을 순서대로 푸는 코드를
# '여기에 코드를 작성하세요' 아래에 작성해 줘.

# ■ 목표
# 원본을 정제해 분석용 파일, 뺀 기록, 처리 내역을 각각 저장하고 건수가 맞는지 검산한다.

# ■ 입력 설명
# events_raw.csv의 열은 이벤트ID, 발생시각, 구역, 유형, 작업자번호, 신뢰도, 사진이다.
# 작업자번호는 앞자리 0이 있는 글자다.
# 발생시각에는 모양이 다른 시각, 잘못된 날짜, 빈칸이 섞여 있다.
# 구역에는 공백과 영문 대소문자가 다르게 입력된 값이 있다.
# 유형에는 띄어쓰기가 다르게 입력된 값이 있다.
# 신뢰도에는 소수와 백분율 단위의 값이 섞여 있다.

# ■ 주어진 데이터



# ■ 사용할 것

# - 함수 3개 이상, 처리 내역 리스트
# - to_datetime, to_numeric, fillna, drop_duplicates
# - to_csv, read_csv, os.makedirs, 비교 연산
# - duplicated, pd.concat
# - str.replace, str.upper
# - df.loc, isna, notna
# - 기본적인 def, return, append, len, print, for문

# ■ 할 일

# ① 표기 통일 → 중복 제거 → 빈칸 표시 → 신뢰도 정리 → 시각 없는 행 분리 순서로 처리하기

# - 표기 통일
#   구역의 공백을 제거하고 영문을 대문자로 통일하기
#   '안전모미착용'을 '안전모 미착용'으로 통일하기

# - 중복 제거
#   완전히 동일한 중복 행은 처음 것만 남기기
#   중복으로 제거한 행은 별도로 보관하기
#   제거한 행에 이유 열 추가하기

# - 빈칸 표시
#   구역의 빈칸은 '구역 미상'으로 채우기
#   유형의 빈칸은 '유형 미상'으로 채우기
#   작업자번호의 빈칸은 그대로 두기
#   사진의 빈칸은 그대로 두기

# - 신뢰도 정리
#   pd.to_numeric을 사용하여 숫자 자료형으로 변환하기
#   백분율로 입력된 신뢰도는 100으로 나누기
#   신뢰도의 빈칸은 그대로 두기

# - 시각 없는 행 분리
#   pd.to_datetime을 사용하여 발생시각을 날짜와 시간 자료형으로 변환하기
#   errors="coerce", format="mixed" 사용하기
#   변환한 결과를 '시각' 열에 저장하기
#   잘못된 날짜와 빈칸은 NaT로 처리하기
#   시각이 없는 행은 별도로 보관하고 이유 열 추가하기

# ② 단계마다 항목, 처리, 건수, 근거를 처리 내역 리스트에 추가하기

# - 항목 : 어떤 데이터를 처리했는지 기록
# - 처리 : 어떤 방법으로 처리했는지 기록
# - 건수 : 처리한 행의 개수 기록
# - 근거 : 해당 방법으로 처리한 이유 기록
# - 처리 내역 리스트를 데이터프레임으로 변환하기
# - 화면에는 항목, 처리, 건수만 출력하기

# ③ 다음 세 파일을 FOLDER에 저장하기

# - events_clean.csv : 정제된 분석용 데이터
# - events_removed.csv : 중복 및 시각 문제로 제거한 데이터와 이유
# - clean_log.csv : 항목, 처리, 건수, 근거가 포함된 처리 내역
# - os.makedirs를 사용하여 저장 폴더 만들기
# - 분석용 데이터는 COLUMNS에 지정된 열 순서로 저장하기
# - index=False, encoding="utf-8-sig" 사용하기
# - 원본 파일은 덮어쓰지 않기

# ④ 검산 1 : 원본 행 수 = 정제된 행 수 + 뺀 행 수

# - 원본 데이터의 행 수 확인하기
# - 정제된 데이터의 행 수 확인하기
# - 제거된 데이터의 행 수 확인하기
# - 비교 연산을 사용하여 결과를 True 또는 False로 출력하기

# ⑤ 검산 2 : 저장한 파일을 다시 읽어 확인하기

# - events_clean.csv 파일을 pd.read_csv로 다시 읽기
# - 저장 전후의 행 수가 동일한지 확인하기
# - 작업자번호의 앞자리 0이 유지되는지 확인하기
# - 시각이 정상적으로 유지되는지 확인하기
# - 검산 결과와 첫 번째 작업자번호, 시각을 출력하기

# ⑥ 관리자에게 보고할 두 줄 출력하기

# - 원본 건수, 중복 건수, 시각 문제 건수, 최종 분석 건수 출력하기
# - 시각을 알 수 없는 이벤트ID를 찾아 현장 기록 확인 요청 문구 출력하기

# ■ 힌트

# - 뺀 행에도 이유 열 추가
# - 중복으로 뺀 행 : df[df.duplicated()]
# - 두 표 합치기 : pd.concat([표1, 표2])
# - 원본 파일은 덮어쓰지 않는다.
# - 작업자번호 앞자리 0 유지 : dtype={"작업자번호": str}
# - 저장 폴더 생성 : os.makedirs(FOLDER, exist_ok=True)
# - 파일 경로 연결 : os.path.join(FOLDER, "파일명.csv")

# ■ 출력 예 (정답 코드 실행 결과)

#     항목           처리  건수
#  구역 표기  빈칸 제거·대문자  11
#  유형 표기     띄어쓰기 통일   5
#   중복 행     처음 것만 남김   8
#  구역 빈칸        구역 미상   4
#  유형 빈칸        유형 미상   2
#  번호 빈칸        그대로 둠  47
#  사진 빈칸        그대로 둠   2
# 신뢰도 단위      100으로 나눔   2
# 신뢰도 빈칸        그대로 둠   4
#  시각 문제        따로 보관   3
# 검산 1: 128 = 117 + 11 True
# 검산 2: True 0055 2026-11-02 06:17:24
# [보고] 원본 128건 중 중복 8건, 시각을 알 수 없는 3건을 빼고 117건을 분석합니다.
# [확인 요청] E0024, E0097, E0104의 발생 시각을 현장 기록과 대조해 주세요.

# ■ 작성 조건

# 조건 1. 위에서 제시한 문법과 배운 기초 문법 범위에서만 작성해 줘.
# 조건 2. 추가 라이브러리나 복잡한 고급 문법은 사용하지 마.
# 조건 3. 출력 결과는 위의 출력 예와 동일한 모양으로 작성해 줘.
# 조건 4. 작성한 코드를 직접 실행하고 출력 예와 일치하는지 검증해 줘.

# 여기에 코드를 작성하세요
# 여기에 코드를 작성하세요
import os  # 폴더 경로를 만들고 폴더를 생성할 때 사용하는 os를 불러온다
import pandas as pd  # pandas를 pd라는 이름으로 불러와 표 데이터를 다룬다

PATH = "data/events_raw.csv"  # 읽을 CSV의 상대 경로를 PATH에 저장한다
FOLDER = os.path.join("safety_note", "day16")  # 두 폴더 이름을 연결해 FOLDER에 저장한다
COLUMNS = ["이벤트ID", "시각", "구역", "유형", "작업자번호", "신뢰도", "사진"]  # 정리한 CSV에 저장할 열 이름을 리스트에 넣는다

work = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # __file__로 현재 파일의 경로를 가져온다. abspath()로 절대 경로를 만들고 dirname()을 두 번 사용해 상위 폴더 경로를 work에 저장한다
PATH = os.path.join(work, "day16", PATH)  # work, "day16", PATH를 연결해 CSV 전체 경로를 PATH에 다시 저장한다
FOLDER = os.path.join(os.path.dirname(work), FOLDER)  # work의 상위 폴더 경로와 FOLDER를 연결해 저장할 폴더 경로를 만든다
raw = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})  # PATH의 CSV를 읽어 raw에 저장한다. encoding은 한글을 읽는 방식을 지정하고, dtype은 작업자번호를 문자열로 읽어 앞자리 0을 유지한다
logs = []  # 데이터 처리 내역을 저장할 빈 리스트를 만든다


def record(item, action, count, reason):  # 항목, 처리 방법, 건수, 근거를 받아 logs에 기록하는 함수를 만든다
    logs.append({"항목": item, "처리": action, "건수": count, "근거": reason})  # 받은 값들을 각각 항목, 처리, 건수, 근거에 넣는다. append()로 딕셔너리 하나를 logs에 추가한다


def unify(df):  # df에 있는 구역과 유형의 표기를 통일하는 함수를 만든다
    zones = df["구역"].str.replace(" ", "").str.upper()  # df["구역"]의 공백을 replace(" ", "")로 지우고 upper()로 영문을 대문자로 바꿔 zones에 저장한다. 예: "a구역 " → "A구역"
    changed = df["구역"].notna() & (df["구역"] != zones)  # 원래 구역이 비어 있지 않고 바꾼 구역과 다른지 확인해 결과를 changed에 저장한다
    record("구역 표기", "빈칸 제거·대문자", len(df.loc[changed]), "같은 구역이 여러 구역으로 집계되지 않도록 한다.")  # changed가 참인 행을 골라 len()으로 건수를 구하고 처리 내역을 logs에 추가한다
    df["구역"] = zones  # zones에 저장한 정리된 구역 값을 df["구역"]에 넣는다

    changed = df["유형"] == "안전모미착용"  # 유형이 "안전모미착용"과 같은지 확인한 결과를 changed에 저장한다
    record("유형 표기", "띄어쓰기 통일", len(df.loc[changed]), "같은 위반 유형을 하나로 집계한다.")  # 유형을 바꿀 행의 건수를 구해 처리 내역을 logs에 추가한다
    df.loc[changed, "유형"] = "안전모 미착용"  # changed가 참인 행의 유형에 "안전모 미착용"을 넣는다
    return df  # 구역과 유형의 표기를 통일한 df를 함수 밖으로 돌려준다


def dedup(df):  # df에서 모든 열의 값이 같은 중복 행을 제거하는 함수를 만든다
    duplicates = df.loc[df.duplicated()].copy()  # duplicated()로 앞에서 나온 행과 같은 행을 찾고, loc로 골라 copy()로 복사해 duplicates에 저장한다
    duplicates["이유"] = "중복 행"  # duplicates에 이유 열을 만들고 모든 행에 "중복 행"을 넣는다
    record("중복 행", "처음 것만 남김", len(duplicates), "모든 열이 같은 기록은 한 번만 센다.")  # 중복 행의 건수를 구해 처리 내역을 logs에 추가한다
    return df.drop_duplicates().copy(), duplicates  # 중복을 제거한 표를 복사해 첫 번째 값으로 돌려주고, 제거할 중복 행을 두 번째 값으로 돌려준다


def fill_missing(df):  # df에서 빈칸을 확인하고 필요한 값만 채우는 함수를 만든다
    record("구역 빈칸", "구역 미상", len(df.loc[df["구역"].isna()]), "구역을 몰라도 사건 건수에 포함한다.")  # isna()로 구역이 비어 있는 행을 찾아 건수를 구하고 logs에 기록한다
    record("유형 빈칸", "유형 미상", len(df.loc[df["유형"].isna()]), "확인되지 않은 위반 유형을 추정하지 않는다.")  # 유형이 비어 있는 행의 건수를 구해 logs에 기록한다
    record("번호 빈칸", "그대로 둠", len(df.loc[df["작업자번호"].isna()]), "작업자번호를 임의로 부여하지 않는다.")  # 작업자번호가 비어 있는 행의 건수를 구해 logs에 기록한다
    record("사진 빈칸", "그대로 둠", len(df.loc[df["사진"].isna()]), "없는 증거 사진의 파일명을 만들지 않는다.")  # 사진이 비어 있는 행의 건수를 구해 logs에 기록한다

    df["구역"] = df["구역"].fillna("구역 미상")  # 구역의 빈칸을 fillna()로 "구역 미상"으로 채워 다시 df["구역"]에 저장한다
    df["유형"] = df["유형"].fillna("유형 미상")  # 유형의 빈칸을 "유형 미상"으로 채워 다시 df["유형"]에 저장한다
    return df  # 구역과 유형의 빈칸을 채운 df를 돌려준다


def clean_confidence(df):  # 신뢰도의 숫자 형식과 단위를 정리하는 함수를 만든다
    df["신뢰도"] = pd.to_numeric(df["신뢰도"], errors="coerce")  # 신뢰도 값을 숫자로 바꿔 다시 저장한다. errors="coerce"는 숫자로 바꿀 수 없는 값을 NaN으로 처리한다
    percent = df["신뢰도"] > 1  # 신뢰도가 1보다 큰지 확인한 결과를 percent에 저장한다. 예: 85 → True
    df.loc[percent, "신뢰도"] = df.loc[percent, "신뢰도"] / 100  # percent가 참인 행의 신뢰도를 100으로 나눠 같은 위치에 저장한다. 예: 85 → 0.85
    record("신뢰도 단위", "100으로 나눔", len(df.loc[percent]), "백분율을 소수로 바꿔 단위를 맞춘다.")  # 100으로 나눈 행의 건수를 구해 logs에 기록한다
    record("신뢰도 빈칸", "그대로 둠", len(df.loc[df["신뢰도"].isna()]), "측정하지 않은 값을 0으로 처리하면 평균이 낮아진다.")  # 신뢰도가 비어 있는 행의 건수를 구해 logs에 기록한다
    return df  # 신뢰도를 정리한 df를 돌려준다


def split_time(df):  # 발생시각을 변환하고 시각을 확인할 수 없는 행을 분리하는 함수를 만든다
    df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 발생시각의 글자를 날짜와 시간으로 바꿔 df["시각"]에 저장한다. errors="coerce"는 잘못된 값을 NaT로 바꾸고, format="mixed"는 각 값의 날짜 형식을 따로 판단한다
    missing = df.loc[df["시각"].isna()].copy()  # 시각이 NaT인 행을 골라 복사한 뒤 missing에 저장한다
    missing["이유"] = "시각 문제"  # missing의 이유 열에 "시각 문제"를 넣는다
    record("시각 문제", "따로 보관", len(missing), "발생 시각을 확인할 때까지 시간대별 분석에서 제외한다.")  # 시각을 확인할 수 없는 행의 건수를 구해 logs에 기록한다
    return df.loc[df["시각"].notna(), COLUMNS], missing  # 시각이 있는 행에서 COLUMNS에 지정한 열만 골라 첫 번째 값으로 돌려주고, 시각에 문제가 있는 행은 두 번째 값으로 돌려준다


df = unify(raw.copy())  # raw를 복사해 unify()에 넣고 구역과 유형의 표기를 통일한 결과를 df에 저장한다
df, duplicates = dedup(df)  # df를 dedup()에 넣는다. 중복을 제거한 표는 df에, 제거한 중복 행은 duplicates에 저장한다
df = fill_missing(df)  # df를 fill_missing()에 넣고 구역과 유형의 빈칸을 채운 결과를 다시 df에 저장한다
df = clean_confidence(df)  # df를 clean_confidence()에 넣고 신뢰도를 정리한 결과를 다시 df에 저장한다
clean, missing = split_time(df)  # df를 split_time()에 넣는다. 시각이 있는 표는 clean에, 시각에 문제가 있는 표는 missing에 저장한다
removed = pd.concat([duplicates, missing])  # duplicates와 missing을 concat()으로 위아래로 합쳐 removed에 저장한다
log = pd.DataFrame(logs)  # logs에 모은 처리 내역을 DataFrame 표로 바꿔 log에 저장한다

print(f"{'항목':>6} {'처리':>12} {'건수':>3}")  # 항목, 처리, 건수라는 제목을 출력한다. >6, >12, >3은 각 칸의 폭을 지정하고 오른쪽으로 맞춘다
widths = {"빈칸 제거·대문자": 10, "띄어쓰기 통일": 11, "100으로 나눔": 13}  # 처리 이름에 맞춰 사용할 출력 칸의 폭을 widths에 저장한다

for row in logs:  # logs에서 처리 내역을 하나씩 꺼내 row에 저장한다
    width = widths.get(row["처리"], 12)  # row의 처리 이름으로 widths에서 폭을 찾는다. 없으면 12를 width에 저장한다
    print(f"{row['항목']:>6} {row['처리']:>{width}} {row['건수']:>3}")  # row에서 항목, 처리, 건수를 꺼내 지정한 폭에 맞춰 출력한다

os.makedirs(FOLDER, exist_ok=True)  # FOLDER 경로에 폴더를 만든다. exist_ok=True는 이미 폴더가 있어도 오류를 내지 않게 한다
clean_path = os.path.join(FOLDER, "events_clean.csv")  # FOLDER와 파일 이름을 연결해 정리한 CSV 경로를 clean_path에 저장한다
clean.to_csv(clean_path, index=False, encoding="utf-8-sig")  # clean을 clean_path에 CSV로 저장한다. index=False는 행 번호를 빼고, encoding은 한글을 저장하는 방식을 지정한다
removed.to_csv(os.path.join(FOLDER, "events_removed.csv"), index=False, encoding="utf-8-sig")  # FOLDER와 파일 이름을 연결해 제거한 행을 CSV로 저장한다
log.to_csv(os.path.join(FOLDER, "clean_log.csv"), index=False, encoding="utf-8-sig")  # log에 있는 처리 내역을 FOLDER의 clean_log.csv에 저장한다

check1 = len(raw) == len(clean) + len(removed)  # 원본 건수가 정리한 건수와 제거한 건수의 합과 같은지 확인해 True 또는 False를 check1에 저장한다
print("검산 1:", len(raw), "=", len(clean), "+", len(removed), check1)  # 원본, 정리, 제거 건수와 검산 결과를 출력한다. 실제 값은 128 = 117 + 11 True다

saved = pd.read_csv(clean_path, encoding="utf-8-sig", dtype={"작업자번호": str}, parse_dates=["시각"])  # 저장한 CSV를 다시 읽어 saved에 저장한다. 작업자번호는 문자열로 읽고, parse_dates는 시각 열을 날짜와 시간으로 바꾼다
check2 = len(saved) == len(clean)  # 다시 읽은 saved와 저장하기 전 clean의 행 개수가 같은지 확인해 check2에 저장한다

if check2:  # 행 개수가 같아 check2가 True이면 각 행의 값을 확인한다
    i = 0  # saved의 첫 번째 행부터 확인할 수 있도록 i에 0을 넣는다
    for index in clean.index:  # clean의 원래 행 번호를 하나씩 꺼내 index에 저장한다
        before = clean.loc[index, "작업자번호"]  # 저장하기 전 작업자번호를 꺼내 before에 저장한다
        after = saved.loc[i, "작업자번호"]  # 저장 후 다시 읽은 작업자번호를 꺼내 after에 저장한다

        if pd.isna(before) != pd.isna(after):  # 저장 전후에 작업자번호가 비어 있는 상태가 달라졌는지 확인한다
            check2 = False  # 빈칸 상태가 달라졌으면 check2에 False를 넣는다

        if pd.notna(before) and pd.notna(after) and before != after:  # 저장 전후 번호가 모두 있고 두 값이 다른지 확인한다
            check2 = False  # 작업자번호가 달라졌으면 check2에 False를 넣는다

        if clean.loc[index, "시각"] != saved.loc[i, "시각"]:  # 저장 전 시각과 다시 읽은 시각이 다른지 확인한다
            check2 = False  # 시각이 달라졌으면 check2에 False를 넣는다

        i += 1  # 다음 saved 행을 확인하도록 i를 1 늘린다. 예: 0 → 1

print("검산 2:", check2, saved.loc[0, "작업자번호"], saved.loc[0, "시각"])  # 검산 결과와 첫 행의 작업자번호, 시각을 출력한다. 실제 값은 True, 0055, 2026-11-02 06:17:24다
print(f"[보고] 원본 {len(raw)}건 중 중복 {len(duplicates)}건, 시각을 알 수 없는 {len(missing)}건을 빼고 {len(clean)}건을 분석합니다.")  # 각 표의 건수를 f문자열에 넣어 출력한다. 실제 건수는 원본 128, 중복 8, 시각 문제 3, 분석 117이다
ids = ", ".join(missing["이벤트ID"])  # missing에서 이벤트ID를 꺼내 join()으로 쉼표와 공백을 사이에 넣어 ids에 저장한다
print(f"[확인 요청] {ids}의 발생 시각을 현장 기록과 대조해 주세요.")  # ids에 저장한 E0024, E0097, E0104를 확인 요청 문장에 넣어 출력한다