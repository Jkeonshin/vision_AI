from pathlib import Path
import pandas as pd
 
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

print(df['유형'].value_counts())

target = df["유형"] == "안전모미착용"            # 띄어쓰기가 빠진 행
print("고치기 전:", target.sum(), "건")
 
df.loc[target, "유형"] = "안전모 미착용"         # [행 조건, 열] = 새 값
print("고친 뒤:", (df["유형"] == "안전모미착용").sum(), "건")

print('---------------------------')
print(df['유형'].value_counts())

df["확인"] = "-"     

print(df)
                            # 새 열 만들기
df.loc[df["구역"].isna(), "확인"] = "구역 확인 필요"
print(df.loc[df["확인"] != "-", ["이벤트ID", "구역", "확인"]])
