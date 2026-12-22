# 슬라이드 33. 종합 실습 - ④ 처리 순서가 결과를 바꾼다 (학생용)
#
# ■ 문제  같은 정리 작업을 순서만 바꿔 실행하고, 최종 행 수가 달라지는 이유를 기록으로 설명한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - 함수를 리스트에 담기, 이중 for문
#   - str.replace, drop_duplicates, to_datetime, notna
#   - df.copy, set, sorted, 이벤트ID 비교
#
# ■ 할 일
#   ① 정리 함수 3개 : unify(표기 통일), dedup(완전히 같은 행 제거), drop_time(시각 없는 행 빼기)
#   ② 순서 A 통일 → 중복 → 시각, 순서 B 중복 → 통일 → 시각으로 각각 실행
#   ③ 단계마다 남은 행 수 출력
#   ④ 두 결과에서 남은 이벤트ID의 중복을 찾아 무엇이 남았는지 출력
#   ⑤ 어떤 순서를 써야 하는지와 이유를 한 줄로 출력
#
# ■ 출력 예
#   순서 A: 128 → unify 128 → dedup 120 → drop_time 117
#   순서 B: 128 → dedup 123 → unify 123 → drop_time 120
#   순서 A에 남은 중복 ID: []
#   순서 B에 남은 중복 ID: ['E0009', 'E0080', 'E0107']
#   E0009의 원래 구역 값: ['A구역', 'A구역 ']
#   정리: 표기를 먼저 통일해야 'A구역'과 'A구역 '을 같은 값으로 보고 중복을 찾는다.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 함수도 리스트에 넣을 수 있다 : [unify, dedup]
#   • 함수 이름 : step.__name__
#   • 매번 원본에서 시작 : raw.copy()
#   • 행 수만 보면 차이의 이유를 알 수 없다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path
import pandas as pd

# 주어진 데이터
raw = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# 여기에 코드를 작성하세요
