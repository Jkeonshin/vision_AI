from pathlib import Path
import pandas as pd  # 표를 다루는 Pandas를 pd라는 이름으로 사용한다.

path = Path(__file__).resolve().parent / "data/events_raw.csv"  # 프로젝트 폴더를 기준으로 원본 CSV를 찾는다.
raw = pd.read_csv(path, encoding="utf-8-sig")  # 기본 설정에서 열의 자료형을 어떻게 정하는지 본다.
df = pd.read_csv(path, encoding="utf-8-sig", dtype={"작업자번호": "string"})  # 번호 앞의 0을 지킨다.
print("크기:", df.shape)  # 행 개수와 열 개수를 순서대로 확인한다.
print("열 이름:", list(df.columns))  # 어떤 항목이 기록되어 있는지 살펴본다.
cols = ["이벤트ID", "발생시각", "구역", "유형"]  # 먼저 확인할 열 네 개를 고른다.
print(df[cols].head(3))  # 표의 앞 세 행을 확인한다.
print(df[cols].tail(2))  # 마지막 두 행을 확인한다.
print("기본 읽기:", raw.loc[0, "작업자번호"])  # 자동으로 숫자가 된 첫 번째 번호를 본다.
print("문자열 지정:", df.loc[0, "작업자번호"])  # 같은 칸을 문자열로 읽어 비교한다.
print("고유 이벤트ID:", df["이벤트ID"].nunique())  # 서로 다른 이벤트 번호를 센다.
print("완전히 중복된 행:", df.duplicated().sum())  # 모든 열이 같은 행 중 첫 행을 제외하고 센다.
print("열별 빈칸 수")  # 어떤 항목에 값이 빠졌는지 확인한다.
print(df.isna().sum())  # 빈칸을 표시한 뒤 열마다 개수를 더한다.
print(df.loc[df["작업자번호"].isna(), "유형"].value_counts(dropna=False))  # 유형이 빈 경우도 포함한다.
