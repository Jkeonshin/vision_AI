# 이벤트 기록을 읽고, 고르고, 세는 함수 모음 (주어진 파일)
import pandas as pd

def load_events(path):                                 # CSV 읽기
    return pd.read_csv(path, encoding="utf-8-sig", dtype={"작업자번호": str}, parse_dates=["시각"])

def filter_events(df, start=None, end=None, zone=None, kind=None):     # 준 조건만 적용해 고르기
    if start is not None:
        df = df[df["시각"] >= pd.Timestamp(start)]
    if end is not None:                                # 종료일의 기록까지 포함
        df = df[df["시각"] < pd.Timestamp(end) + pd.Timedelta(days=1)]
    if zone is not None:
        df = df[df["구역"] == zone]
    if kind is not None:
        df = df[df["유형"] == kind]
    return df

def count_by(df, column):                              # 구역별, 유형별 건수 (많은 순서)
    table = df.groupby(column).size().reset_index(name="건수")
    return table.sort_values("건수", ascending=False)

def count_by_hour(df):                                 # 0~23시 건수 (늘 24줄)
    hour = df.groupby(df["시각"].dt.hour).size().reindex(range(24), fill_value=0)
    return pd.DataFrame({"시": hour.index, "건수": hour.values})
