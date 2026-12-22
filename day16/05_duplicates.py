from pathlib import Path  # 실행 위치가 달라도 파일 경로를 찾는다.
import pandas as pd  # 표를 다루는 판다스를 불러온다.

path = Path(__file__).resolve().parents[2] / "data" / "events_raw.csv"  # 프로젝트의 원본 CSV를 찾는다.
df = pd.read_csv(path, encoding="utf-8-sig", dtype={"작업자번호": str})  # 번호 앞의 0을 유지한다.
before = len(df)  # 정리 전 행 수를 저장한다.
print("통일 전 중복:", df.duplicated().sum())  # 모든 열이 같은 반복 행만 센다.

df["구역"] = df["구역"].str.replace(" ", "").str.upper()  # 공백을 없애고 구역 문자를 대문자로 바꾼다.
df.loc[df["유형"] == "안전모미착용", "유형"] = "안전모 미착용"  # 유형의 띄어쓰기를 맞춘다.
print("통일 후 중복:", df.duplicated().sum())  # 표기 통일 후 다시 센다.

dup = df.duplicated(subset="이벤트ID", keep="first")  # 같은 ID의 두 번째 행부터 표시한다.
print("중복 ID:", df.loc[dup, "이벤트ID"].unique().tolist())  # 반복된 ID를 한 번씩 출력한다.
df = df.drop_duplicates(keep="first").copy()  # 모든 값이 같은 경우에만 첫 행을 남긴다.
print("행 수:", before, "→", len(df))  # 제거 전후 행 수를 비교한다.

df["시각"] = pd.to_datetime(df["발생시각"], format="mixed", errors="coerce")  # 잘못된 시각은 NaT로 둔다.
df = df.sort_values(["구역", "유형", "시각"])  # 같은 구역과 유형 안에서 시간순으로 정렬한다.
df["차이초"] = df["시각"].diff().dt.total_seconds()  # 바로 앞 행과의 시간 차이를 초로 구한다.
same = df.duplicated(subset=["구역", "유형"], keep="first")  # 정렬했으므로 각 묶음의 첫 행만 제외한다.
known = df["구역"].notna() & df["유형"].notna()  # 구역이나 유형이 없으면 비교에서 제외한다.
suspect = same & known & (df["차이초"] <= 60)  # 같은 묶음에서 60초 이내인 행을 찾는다.
df["비고"] = ""  # 표시할 빈 열을 만든다.
df.loc[suspect, "비고"] = "연속 감지 의심"  # 행을 지우지 않고 표시만 한다.
print("의심 기록:", suspect.sum(), "건")  # 조건을 만족한 행의 개수를 센다.
print(df.loc[suspect, ["이벤트ID", "시각", "구역", "차이초", "비고"]])  # 판정 근거를 함께 출력한다.
print("정리: ID가 다르면 별개의 사건일 수 있어 삭제하지 않고 확인 대상으로 남긴다.")  # 보존 이유를 설명한다.
