# 슬라이드 10. 실습 - 이벤트 파일 첫 진단 (학생용)
#
# ■ 문제  처음 받은 이벤트 CSV의 크기, 열, 빈칸, 값의 종류를 확인하고 정리해야 할 점을 목록으로 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - pd.read_csv(dtype), shape, columns
#   - isna, sum, nunique, value_counts
#   - pd.to_numeric(errors='coerce'), f-string, 리스트
#
# ■ 할 일
#   ① 작업자번호를 글자로 읽고 행 수와 열 수 출력
#   ② 열마다 빈칸 수와 값의 종류 수를 한 줄씩 출력
#   ③ 유형별 건수를 value_counts로 확인
#   ④ 신뢰도를 숫자로 바꿔 1보다 큰 값의 수와 숫자가 아닌 값의 수 출력
#   ⑤ 발견한 문제를 리스트에 모아 번호를 붙여 출력
#
# ■ 출력 예
#   128행 7열
#   이벤트ID: 빈칸 0, 종류 120
#   발생시각: 빈칸 1, 종류 119
#   구역: 빈칸 4, 종류 10
#   유형: 빈칸 2, 종류 4
#   작업자번호: 빈칸 52, 종류 43
#   신뢰도: 빈칸 3, 종류 37
#   사진: 빈칸 2, 종류 2
#   유형
#   위험구역 침범    60
#   안전모 미착용    52
#   출입 미승인      9
#   안전모미착용      5
#   Name: count, dtype: int64
#   1보다 큰 신뢰도: 2 / 숫자가 아닌 값: 1
#   1. 구역 표기가 여러 가지다
#   2. 같은 이벤트ID가 8행 더 있다
#   3. 신뢰도 단위가 섞여 있다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path
import pandas as pd

# 주어진 데이터
PATH = Path(__file__).resolve().parent / "data/events_raw.csv"
REAL_ZONES = 4                                         # 실제 구역 수 (A, B, C, 출입구)

# 여기에 코드를 작성하

df = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})
rows, cols = df.shape                                  # (행, 열)
print(f"{rows}행 {cols}열")

for col in df.columns:                                 # 열을 하나씩 살펴본다
    print(f"{col}: 빈칸 {df[col].isna().sum()}, 종류 {df[col].nunique()}")
print(df["유형"].value_counts())

score = pd.to_numeric(df["신뢰도"], errors="coerce")   # 글자는 빈칸이 된다
too_big = (score > 1).sum()                            # 0~1이어야 하는 값
not_number = score.isna().sum() - df["신뢰도"].isna().sum()   
# 새로 생긴 빈칸
print("1보다 큰 신뢰도:", too_big, "/ 숫자가 아닌 값:", not_number)

problems = []                                          # 발견한 문제
if df["구역"].nunique() > REAL_ZONES:
    problems.append("구역 표기가 여러 가지다")

if df["이벤트ID"].nunique() < rows:
    problems.append(f"같은 이벤트ID가 {rows - df['이벤트ID'].nunique()}행 더 있다")
if too_big > 0:
    problems.append("신뢰도 단위가 섞여 있다")
for i, p in enumerate(problems, 1):
    print(f"{i}. {p}")
