# 슬라이드 29. 종합 실습 - ② 데이터 품질 점검표 (학생용)
#
# ■ 문제  열마다 빈칸과 규칙에 맞지 않는 값을 세어 점검표 CSV를 만들고 우선 정리할 열을 고른다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - isna, str.fullmatch, isin, between
#   - pd.to_datetime, pd.to_numeric(errors='coerce')
#   - 딕셔너리 리스트, pd.DataFrame, to_csv, sort_values
#
# ■ 할 일
#   ① 규칙 정하기 : 이벤트ID는 E와 숫자 4개, 구역·유형은 정해진 목록 안의 값, 시각은 변환 가능, 신뢰도는 0~1
#   ② 열마다 값이 있지만 규칙에 맞지 않는 행의 수 계산
#   ③ 빈칸 수, 빈칸 비율(%), 규칙 위반 수를 표로 만들기
#   ④ 규칙 위반이 많은 순서로 정렬해 출력
#   ⑤ safety_note/day16/quality_report.csv로 저장하고 가장 먼저 정리할 열 출력
#
# ■ 출력 예
#       열  빈칸  빈칸 비율  규칙 위반                            예
#      구역   4    3.1     11               'A구역 ', 'A 구역'
#      유형   2    1.6      5                     '안전모미착용'
#     신뢰도   3    2.3      3                  '미측정', '81'
#    발생시각   1    0.8      2 '확인중', '2026-11-31 21:10:00'
#   이벤트ID   0    0.0      0                             
#   가장 먼저 정리할 열: 구역
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 규칙 위반 = 값이 있고(notna) 규칙에 안 맞는 것
#   • ~ 기호는 True와 False를 뒤집는다
#   • E와 숫자 4개 : str.fullmatch(r'E\d{4}')
#   • 신뢰도 : between(0, 1)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype=str)   # 모두 글자로
ZONES = ["A구역", "B구역", "C구역", "출입구"]
TYPES = ["안전모 미착용", "위험구역 침범", "출입 미승인"]
FOLDER = os.path.join("safety_note", "day16")

# 여기에 코드를 작성하세요
