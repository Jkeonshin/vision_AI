#page22

from pathlib import Path
import pandas as pd
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df['시각'] = pd.to_datetime(df['발생시각'], errors='coerce', format='mixed')
before = len(df)

df['구역'] = df['구역'].fillna('구역 미상')
print(df['구역'].isna().sum())
# 0 -> 결측이 없다 

clean =df['구역'] = df['구역'].fillna('구역 미상')
removed = df[df['시각'].isna()]
print("전체", before, "= 남김", len(clean), "+ 뺌", len(removed))

# 사용할것 isna, fillna, dropna(subset), notna · pd.to_numeric(errors='coerce'), df.loc · 리스트append, pd.DataFrame, 함수
# ① 구역과유형의빈칸을'구역미상', '유형미상'으로채우기
# ② 신뢰도를숫자로바꾸고1보다큰값은100으로나누기, 빈칸은채우지않기
# ③ 시각을바꿀수없는행은따로보관하고본표에서빼기
# ④ 항목, 처리, 건수, 근거를표로만들어출력
# ⑤ 신뢰도빈칸을0으로채우면평균이어떻게변하는지비교해출력
# 확인: 구역미상4건, 유형미상2건, 시각문제3건- 0으로채우면평균이낮아진다


import pandas as pd
# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
log = []                                               # 처리 내역
def note(item, action, count, reason):                 # 내역 한 줄 추가
    log.append({"항목": item, "처리": action, "건수": int(count), "근거": reason})
note("구역 빈칸", "구역 미상", df["구역"].isna().sum(), "발생은 확실함")
note("유형 빈칸", "유형 미상", df["유형"].isna().sum(), "발생은 확실함")
df["구역"] = df["구역"].fillna("구역 미상")            # 세고 나서 채운다
df["유형"] = df["유형"].fillna("유형 미상")
score = pd.to_numeric(df["신뢰도"], errors="coerce")
note("신뢰도 단위", "100으로 나눔", (score > 1).sum(), "퍼센트로 적힌 값")
score.loc[score > 1] = score / 100                     # 81 → 0.81
df["신뢰도"] = score
note("신뢰도 빈칸", "그대로 둠", score.isna().sum(), "측정값을 지어내지 않음")
removed = df[df["시각"].isna()]                        # 뺀 행 보관
clean = df.dropna(subset=["시각"])
note("시각 문제", "본 표에서 뺌", len(removed), "시간대 분석 불가")
note("번호 빈칸", "그대로 둠", clean["작업자번호"].isna().sum(), "누구인지 확인 안 됨")
print(pd.DataFrame(log))
print("행 수:", len(df), "=", len(clean), "+", len(removed))
print("신뢰도 평균:", round(df["신뢰도"].mean(), 3), "/ 0으로 채우면:", round(df["신뢰도"].fillna(0).mean(), 3))


