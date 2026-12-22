# 슬라이드 10. 실습 - 구역별 집계표 만들기 (학생용)
#
# ■ 문제  구역마다 건수, 비율, 평균 신뢰도, 작업자번호를 확인한 건수를 한 표로 만들고 합계를 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - groupby, agg(새 열=(열, 계산))
#   - count, mean, sum, round
#   - reset_index, sort_values, to_string
#
# ■ 할 일
#   ① 구역별 건수, 평균 신뢰도, 번호가 있는 건수를 agg로 계산
#   ② 전체에서 차지하는 비율(%) 열 추가 (소수 첫째 자리)
#   ③ 건수가 많은 순서로 정렬해 출력
#   ④ 건수의 합이 전체 행 수와 같은지 True / False로 출력
#   ⑤ '구역 미상'을 표에서 지우지 않고 남기는 이유를 한 줄로 출력
#
# ■ 출력 예
#      구역  건수  평균_신뢰도  번호_확인   비율
#     A구역  52    0.80     22 44.4
#     B구역  31    0.81     23 26.5
#     C구역  18    0.76     13 15.4
#     출입구  12    0.76     12 10.3
#   구역 미상   4    0.79      1  3.4
#   합계 확인: True 117
#   비율 합계: 100.0
#   정리: 구역 미상을 지우면 합계가 113건이 되어 전체 건수와 맞지 않는다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# practice_student/01_zone_table.py 파일의 '할 일'을 순서대로 푸는 코드를 '여기에 코드를 작성하세요' 아래에 작성해 줘.
# 입력 설명: events.csv의 열은 이벤트ID, 시각, 구역, 유형, 작업자번호, 신뢰도, 사진이고 시각은 날짜로 읽었다.
# 조건 1. 다음만 사용해: groupby, agg(새 열=(열, 계산)) / count, mean, sum, round / reset_index, sort_values, to_string
# 조건 2. 이 밖의 라이브러리나 문법은 쓰지 마. 주어진 데이터 부분은 고치지 마.
# 조건 3. 출력은 파일의 '출력 예'와 같은 모양으로 해 줘.
# 조건 4. 주석은 달지 마. 주석은 내가 직접 단다.


import pandas as pd

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("/Users/jongkeonshin/workspace/work/day17/data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])

# 여기에 코드를 작성하세요

table = df.groupby("구역").agg(
    건수=("이벤트ID", "count"),
    평균_신뢰도=("신뢰도", "mean"),
    번호_확인=("작업자번호", "count")
).reset_index()

total = df["이벤트ID"].count()
table["평균_신뢰도"] = table["평균_신뢰도"].round(2)
table["비율"] = (table["건수"] / total * 100).round(1)

table = table.sort_values("건수", ascending=False)
print(table.to_string(index=False))

count_sum = table["건수"].sum()
print("합계 확인:", count_sum == total, count_sum)
print("비율 합계:", table["비율"].sum().round(1))

known = table[table["구역"] != "구역 미상"]["건수"].sum()
print(f"정리: 구역 미상을 지우면 합계가 {known}건이 되어 전체 건수와 맞지 않는다.")
