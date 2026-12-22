from pathlib import Path
import pandas as pd  # 데이터 분석을 위한 판다스 불러오기

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str})  # 작업자번호 앞자리 0 유지

before = len(df)  # 중복 제거 전 전체 행 수 저장 → 128행


# ① 표기 통일 전후 중복 비교

print("통일 전 중복:", df.duplicated().sum())  # 완전히 같은 행의 개수 → 5건

df["구역"] = df["구역"].str.replace(" ", "").str.upper()
# 구역의 공백을 제거하고 영문을 대문자로 통일한다.
# ' A구역', 'A 구역', 'a구역' → 'A구역'

df.loc[df["유형"] == "안전모미착용", "유형"] = "안전모 미착용"
# 안전모 미착용의 띄어쓰기를 통일한다.

print("통일 후 중복:", df.duplicated().sum())  # 표기 통일 후 중복 → 8건


# ② 중복 이벤트ID 출력 및 중복 제거

dup = df.duplicated(subset="이벤트ID", keep="first")
# 이벤트ID를 기준으로 첫 번째 기록을 제외한 중복 행을 True로 표시한다.

print("중복 ID:", df.loc[dup, "이벤트ID"].unique().tolist())
# 중복된 행에서 이벤트ID만 가져와 목록으로 출력한다.

df = df.drop_duplicates(keep="first").copy()
# 모든 값이 동일한 중복 행은 첫 번째 기록만 남긴다.

print("행 수:", before, "→", len(df))
# 중복 제거 전후 행 수 비교 → 128행에서 120행


# ③ 구역, 유형, 시각 순서로 정렬하고 시간 차이 계산

df["시각"] = pd.to_datetime(df["발생시각"],
                          errors="coerce", format="mixed")
# 문자열을 날짜·시간 자료형으로 변환한다.
# 변환할 수 없는 값은 NaT로 처리한다.

df = df.sort_values(["구역", "유형", "시각"])
# 같은 구역과 유형끼리 모은 후 시간순으로 정렬한다.

df["차이초"] = df["시각"].diff().dt.total_seconds()
# diff() → 바로 앞 행과 현재 행의 시간 차이를 계산한다.
# dt.total_seconds() → 시간 차이를 초 단위 숫자로 변환한다.


# ④ 연속 감지 의심 표시

same = df.duplicated(subset=["구역", "유형"], keep="first")
# 정렬된 상태이므로 구역과 유형이 같은 묶음에서 첫 행을 제외한다.

known = df["구역"].notna() & df["유형"].notna()
# 구역과 유형이 모두 있는 기록만 비교한다.

suspect = same & known & (df["차이초"] <= 60)
# 같은 구역, 같은 유형이고 시간 차이가 60초 이내인 경우 True

df["비고"] = ""  # 비고라는 새로운 열을 만들고 빈칸으로 시작한다.

df.loc[suspect, "비고"] = "연속 감지 의심"
# 조건을 만족하는 행의 비고에만 연속 감지 의심을 입력한다.

print("의심 기록:", suspect.sum(), "건")
# True인 행을 합산하여 의심 기록 개수를 출력한다.

print(df.loc[suspect, ["이벤트ID", "시각", "구역", "차이초", "비고"]])
# 의심 기록과 시간 차이를 함께 출력한다.


# ⑤ 의심 기록을 삭제하지 않은 이유

print("정리: ID가 다르면 별개의 사건일 수 있어 삭제하지 않고 확인 대상으로 남긴다.")