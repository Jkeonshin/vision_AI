# practice_student/05_duplicates.py 파일의 '할 일'을 순서대로 푸는 코드를 '여기에 코드를 작성하세요' 아래에 작성해 줘.
# 입력 설명: events_raw.csv의 열은 이벤트ID, 발생시각, 구역, 유형, 작업자번호, 신뢰도, 사진이다. 작업자번호는 앞자리 0이 있는 글자다. 발생시각에는 모양이 다른 시각, 잘못된 날짜, 빈칸이 섞여 있다.
# 조건 1. 다음만 사용해: duplicated(subset, keep), drop_duplicates / str.replace, str.upper / sort_values, diff, dt.total_seconds, df.loc
# 조건 2. 이 밖의 라이브러리나 문법은 쓰지 마. 주어진 데이터 부분은 고치지 마.
# 조건 3. 출력은 파일의 '출력 예'와 같은 모양으로 해 줘.
# 조건 4. 주석은 달지 마. 주석은 내가 직접 단다.

from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# 여기에 코드를 작성하세요
print("통일 전 중복:", len(df.loc[df.duplicated()]))

df["구역"] = df["구역"].str.replace(" ", "").str.upper()
df.loc[df["유형"] == "안전모미착용", "유형"] = "안전모 미착용"
print("통일 후 중복:", len(df.loc[df.duplicated()]))

before = len(df)
dup = df.duplicated(subset="이벤트ID", keep="first")
print("중복 ID:", list(df.loc[dup, "이벤트ID"].drop_duplicates()))
df = df.drop_duplicates(subset="이벤트ID", keep="first")
print("행 수:", before, "→", len(df))

df["시각"] = pd.to_datetime(df["발생시각"], format="mixed", errors="coerce")
df = df.sort_values(["구역", "유형", "시각"])
df["차이초"] = df["시각"].diff().dt.total_seconds()

same = df.duplicated(subset=["구역", "유형"], keep="first")
suspect = same & (df["차이초"] <= 60)
df["비고"] = ""
df.loc[suspect, "비고"] = "연속 감지 의심"

print("의심 기록:", len(df.loc[suspect]), "건")
print(df.loc[suspect, ["이벤트ID", "시각", "구역", "비고"]])
print("정리: ID가 다르면 서로 다른 사건일 수 있어, 지우지 않고 확인 대상으로 남긴다.")
