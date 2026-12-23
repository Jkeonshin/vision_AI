# 종합실습3

# practice_student/08_shift_search.py 파일의 '할 일'을 순서대로 푸는 코드를
# '여기에 코드를 작성하세요' 아래에 작성해 줘.

# ■ 목표
# 기간, 구역, 근무조를 골라 기록을 조회하고, 조건에 맞는 기록이 없으면 사유를 보여 준다.

# ■ 입력 설명
# events_raw.csv의 열은 이벤트ID, 발생시각, 구역, 유형, 작업자번호, 신뢰도, 사진이다.
# 작업자번호는 앞자리 0이 있는 글자다.
# 발생시각에는 모양이 다른 시각, 잘못된 날짜, 빈칸이 섞여 있다.

# ■ 주어진 데이터

# import pandas as pd

# df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# queries = [("2026-11-05", "2026-11-05", "A구역", None),
#            ("2026-11-09", "2026-11-13", None, "야간조"),
#            ("2026-11-07", "2026-11-08", None, None),
#            ("2026-11-10", "2026-11-09", "B구역", None)]

# ■ 사용할 것

# - pd.Timestamp, pd.Timedelta, dt.hour
# - 기본값이 None인 매개변수, if문
# - &, df.loc, sort_values, to_string
# - pd.to_datetime, str.replace, str.upper, drop_duplicates
# - 기본적인 for문, len, head, print, return

# ■ 할 일

# ① 시각 변환, 구역 표기 통일, 중복 제거로 조회용 표 만들기

# ② 근무조 열 추가
#    - 6~13시 : 오전조
#    - 14~21시 : 오후조
#    - 나머지 : 야간조

# ③ search(start, end, zone=None, shift=None) 함수 만들기
#    종료일 하루 전체가 포함되게 조회하기

# ④ 조건을 주지 않은 항목은 전체를 대상으로 하기

# ⑤ 시작일이 종료일보다 늦거나 결과가 0건이면 사유 출력하기

# ⑥ 주어진 조건 4가지로 시험하기

# ■ 힌트

# - 종료일 포함 : 시각 < 종료일 + pd.Timedelta(days=1)
# - if zone is not None: 일 때만 조건 추가
# - if shift is not None: 일 때만 조건 추가
# - 근무조는 기본값을 야간조로 두고 loc로 바꾸기
# - dt.hour는 0~23
# - 발생시각 변환 시 errors="coerce", format="mixed" 사용
# - 구역의 공백을 제거하고 영문을 대문자로 통일하기
# - 조회 결과는 시각 기준 오름차순으로 정렬하기
# - 전체 건수를 출력하고 상위 3개 기록만 보여 주기
# - to_string(index=False)를 사용하여 인덱스 없이 출력하기

# ■ 출력 예 (정답 코드 실행 결과)

# [2026-11-05 ~ 2026-11-05] 구역 A구역 / 근무조 전체
#   건수: 10
# 이벤트ID                  시각  구역      유형
# E0045 2026-11-05 08:05:24 A구역 안전모 미착용
# E0046 2026-11-05 09:08:25 A구역 안전모 미착용
# E0047 2026-11-05 10:49:26 A구역 안전모 미착용
# [2026-11-09 ~ 2026-11-13] 구역 전체 / 근무조 야간조
#   건수: 5
# 이벤트ID                  시각  구역      유형
# E0082 2026-11-09 23:26:12 B구역 안전모 미착용
# E0091 2026-11-10 22:55:48 출입구 출입 미승인
# E0092 2026-11-11 01:03:20 C구역 안전모 미착용
# [2026-11-07 ~ 2026-11-08] 구역 전체 / 근무조 전체
#   사유: 조건에 맞는 기록이 없습니다
# [2026-11-10 ~ 2026-11-09] 구역 B구역 / 근무조 전체
#   사유: 시작일이 종료일보다 늦습니다

# ■ 작성 조건

# 조건 1. 위에서 제시한 문법과 배운 기초 문법 범위에서만 작성해 줘.
# 조건 2. 추가 라이브러리나 복잡한 고급 문법은 사용하지 마.
# 조건 3. 출력 결과는 위의 출력 예와 동일한 모양으로 작성해 줘.
# 조건 4. 작성한 코드를 직접 실행하고 출력 예와 일치하는지 검증해 줘.
import pandas as pd  # pandas를 pd라는 이름으로 불러와 표 데이터를 다룬다

df = pd.read_csv("/Users/jongkeonshin/workspace/work/day16/data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # CSV 파일을 읽어 df에 저장한다. encoding="utf-8-sig"는 한글을 올바르게 읽고, dtype={"작업자번호": str}는 작업자번호를 문자열로 읽어 앞자리 0을 유지한다

queries = [("2026-11-05", "2026-11-05", "A구역", None),  # 시작일과 종료일이 11월 5일이고, A구역을 조회한다. None은 근무조를 지정하지 않았다는 뜻이다
           ("2026-11-09", "2026-11-13", None, "야간조"),  # 11월 9일부터 13일까지 조회한다. 구역은 전체이고 근무조는 야간조다
           ("2026-11-07", "2026-11-08", None, None),      # 11월 7일부터 8일까지 전체 구역과 전체 근무조를 조회한다
           ("2026-11-10", "2026-11-09", "B구역", None)]   # 시작일이 종료일보다 늦은 경우를 확인할 조회 조건을 저장한다

# 여기에 코드를 작성하세요

df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # df["발생시각"]에서 가져온 글자를 pd.to_datetime으로 날짜와 시간으로 바꿔 df["시각"]에 저장한다. errors="coerce"는 잘못된 날짜나 빈칸을 NaT로 바꾸고, format="mixed"는 각 값의 날짜 형식을 따로 판단한다
df["구역"] = df["구역"].str.replace(" ", "").str.upper()  # df["구역"]에서 가져온 글자의 공백을 str.replace(" ", "")로 지우고, str.upper()로 영문을 대문자로 바꿔 다시 df["구역"]에 저장한다. 예: " a 구역" → "A구역"
df = df.drop_duplicates(subset="이벤트ID", keep="first")  # df에서 중복된 기록을 제거하고 다시 df에 저장한다. subset="이벤트ID"는 이벤트ID를 기준으로 비교하고, keep="first"는 같은 ID 중 첫 번째 기록만 남긴다
hour = df["시각"].dt.hour  # df["시각"]에서 dt.hour로 시간 숫자만 꺼내 hour에 저장한다. 예: 08:05:24 → 8

df["근무조"] = "야간조"  # df에 근무조 열을 만들고 모든 기록에 "야간조"를 먼저 넣는다
df.loc[(hour >= 6) & (hour < 14), "근무조"] = "오전조"  # hour가 6 이상이고 14 미만인 기록을 골라 근무조에 "오전조"를 넣는다. &는 두 조건을 모두 만족해야 한다는 뜻이다. 예: 8 → 오전조
df.loc[(hour >= 14) & (hour < 22), "근무조"] = "오후조"  # hour가 14 이상이고 22 미만인 기록을 골라 근무조에 "오후조"를 넣는다. 예: 15 → 오후조


def search(start, end, zone=None, shift=None):  # search 함수를 만든다. start는 시작일, end는 종료일, zone은 구역, shift는 근무조를 받는다. zone과 shift를 안 주면 None으로 시작한다
    zone_name = "전체" if zone is None else zone  # zone이 None이면 "전체"를 zone_name에 넣고, 아니면 zone의 값을 넣는다. 예: "A구역" → "A구역"
    shift_name = "전체" if shift is None else shift  # shift가 None이면 "전체"를 shift_name에 넣고, 아니면 shift의 값을 넣는다. 예: "야간조" → "야간조"
    print(f"[{start} ~ {end}] 구역 {zone_name} / 근무조 {shift_name}")  # f문자열의 중괄호 안에 각 변수의 값을 넣어 출력한다. 예: [2026-11-05 ~ 2026-11-05] 구역 A구역 / 근무조 전체
    start_day = pd.Timestamp(start)  # start의 날짜 글자를 pd.Timestamp로 날짜와 시간 값으로 바꿔 start_day에 저장한다. 예: "2026-11-05" → 2026-11-05 00:00:00
    end_day = pd.Timestamp(end)  # end의 날짜 글자를 날짜와 시간 값으로 바꿔 end_day에 저장한다. 예: "2026-11-05" → 2026-11-05 00:00:00

    if start_day > end_day:  # start_day가 end_day보다 늦은 날짜인지 확인한다. 예: 11월 10일 > 11월 9일이면 참이다
        print("  사유: 시작일이 종료일보다 늦습니다")  # 시작일이 종료일보다 늦으면 해당 사유를 출력한다
        return  # 현재 search 함수를 끝낸다. 아래 조회 코드는 실행하지 않는다

    next_day = end_day + pd.Timedelta(days=1)  # pd.Timedelta(days=1)로 하루를 만들고 end_day에 더해 next_day에 저장한다. 예: 2026-11-05 00:00:00 → 2026-11-06 00:00:00
    condition = (df["시각"] >= start_day) & (df["시각"] < next_day)  # df["시각"]이 시작일 이상이고 다음 날 0시보다 작은지 확인한 값을 condition에 저장한다. 11월 5일 조회라면 5일 하루 전체가 포함된다

    if zone is not None:  # zone에 구역이 들어 있는지 확인한다. 예: "A구역"이면 참이고 None이면 거짓이다
        condition = condition & (df["구역"] == zone)  # 위에서 만든 기간 조건에 구역이 같은 조건을 추가해 condition에 다시 저장한다. zone이 "A구역"이면 A구역 기록만 남는다
    if shift is not None:  # shift에 근무조가 들어 있는지 확인한다. 예: "야간조"이면 참이다
        condition = condition & (df["근무조"] == shift)  # 기존 조건에 근무조가 같은 조건을 추가해 condition에 다시 저장한다. shift가 "야간조"이면 야간조 기록만 남는다
    result = df.loc[condition, ["이벤트ID", "시각", "구역", "유형"]]  # df.loc로 condition이 참인 행을 고르고, 지정한 4개 열만 꺼내 result에 저장한다

    if len(result) == 0:  # len(result)로 조회한 기록 수를 구하고 0개인지 확인한다. 세 번째 조회에서는 0이 된다
        print("  사유: 조건에 맞는 기록이 없습니다")  # 기록 수가 0이면 조회 결과가 없다는 사유를 출력한다
        return  # 현재 함수를 끝내고 다음 조회로 넘어간다
    result = result.sort_values("시각")  # result를 sort_values("시각")로 시각이 빠른 순서대로 정렬해 다시 result에 저장한다

    print("  건수:", len(result))  # len(result)로 전체 기록 수를 구해 출력한다. 첫 번째 조회는 10건, 두 번째 조회는 5건이다
    table = result.head(3).to_string(index=False)  # result에서 head(3)으로 앞의 3개 기록을 꺼내고, to_string(index=False)로 인덱스 없는 글자로 바꿔 table에 저장한다
    header, rows = table.split("\n", 1)  # table에서 줄바꿈 문자 "\n"을 기준으로 한 번 나눈다. 첫 줄은 header에 넣고 나머지 기록은 rows에 넣는다

    print(header)  # header에 저장한 열 이름인 이벤트ID, 시각, 구역, 유형을 출력한다
    print(rows.replace("  ", " "))  # rows에서 공백 두 칸을 한 칸으로 바꿔 기록을 출력한다

for start, end, zone, shift in queries:  # queries에서 조회 조건을 하나씩 꺼내 start, end, zone, shift에 넣는다. 첫 번째는 "2026-11-05", "2026-11-05", "A구역", None이다
    search(start, end, zone, shift)  # 위에서 꺼낸 값 4개를 search 함수에 넣어 조회한다. queries의 조건 4개를 차례대로 실행한다