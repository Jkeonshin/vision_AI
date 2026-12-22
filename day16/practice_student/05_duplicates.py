# 슬라이드 26. 실습 - 중복 기록 찾아 정리하기 (학생용)
#
# ■ 문제  확실한 중복은 지우고, 비슷하지만 확실하지 않은 기록은 표시만 남긴다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - duplicated(subset, keep), drop_duplicates
#   - str.replace, str.upper
#   - sort_values, diff, dt.total_seconds, df.loc
#
# ■ 할 일
#   ① 표기를 통일하기 전과 후에 완전히 같은 행의 수를 비교
#   ② 중복된 이벤트ID 목록을 출력하고 처음 것만 남기기
#   ③ 구역, 유형, 시각 순서로 정렬하고 바로 앞 기록과의 시간 차이(초) 계산
#   ④ 구역과 유형이 앞 기록과 같고 60초 이내이면 '연속 감지 의심' 표시
#   ⑤ 의심 기록을 지우지 않은 이유를 한 줄로 출력
#
# ■ 출력 예
#   통일 전 중복: 5
#   통일 후 중복: 8
#   중복 ID: ['E0009', 'E0030', 'E0064', 'E0080', 'E0087', 'E0095', 'E0107', 'E0119']
#   행 수: 128 → 120
#   의심 기록: 3 건
#        이벤트ID                  시각   구역        비고
#   69   E0067 2026-11-06 15:08:39  A구역  연속 감지 의심
#   94   E0090 2026-11-10 20:07:59  A구역  연속 감지 의심
#   108  E0103 2026-11-12 11:02:04  A구역  연속 감지 의심
#   정리: ID가 다르면 서로 다른 사건일 수 있어, 지우지 않고 확인 대상으로 남긴다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# 여기에 코드를 작성하세요
before = df.duplicated()

df["구역"] = df["구역"].str.replace(" ", "").str.upper()
df["유형"] = df["유형"].str.replace("안전모미착용", "안전모 미착용")
after = df.duplicated()

duplicate_ids = df.loc[df.duplicated(subset="이벤트ID", keep="first"), "이벤트ID"]
clean = df.drop_duplicates(keep="first")
