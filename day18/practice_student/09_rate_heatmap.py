# 슬라이드 33. 종합 실습 - ④ 인원 대비 발생률과 피벗 표 (선택) (학생용)
#
# ■ 문제  구역 정보를 결합해 10명당 건수로 순위를 다시 매기고, 구역·시간대 피벗 표를 색 지도로 나타낸다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - merge(on, how='left'), isna
#   - pivot_table(index, columns, aggfunc, fill_value)
#   - px.imshow(text_auto), sort_values, rank
#
# ■ 할 일
#   ① 구역별 건수에 zone_info.csv의 작업과 인원을 결합
#   ② 10명당 건수를 계산하고 건수 순위와 나란히 출력
#   ③ 인원 정보가 없는 구역과 이벤트가 없는 구역을 각각 찾기
#   ④ 4시간 단위(0~3, 4~7, … 20~23시)로 구역·시간대 피벗 표 만들기
#   ⑤ 피벗 표를 px.imshow로 그려 heatmap.html로 저장
#   ⑥ 건수 순위와 발생률 순위가 다른 이유 출력
#
# ■ 출력 예
#    구역    작업   인원  건수  건수 순위  10명당
#   C구역 자재 창고  9.0  18      3  20.0
#   A구역   프레스 30.0  52      1  17.3
#   출입구 출입 관리  8.0  12      4  15.0
#   B구역    용접 25.0  31      2  12.4
#   인원 정보 없음: ['구역 미상']
#   이벤트 없음: ['D구역']
#   시간대    00~03시  04~07시  08~11시  12~15시  16~19시  20~23시
#   구역                                                   
#   A구역         0       5      17      14       5      11
#   B구역         0       1       7      13       3       7
#   C구역         2       1      10       3       1       1
#   구역 미상       0       1       1       1       0       1
#   출입구         0       2       1       5       3       1
#   피벗 합계: 117 / 저장: True
#   정리: A구역은 인원이 많아 건수도 많다. 인원으로 나누면 C구역이 가장 높다.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • how='left'면 짝이 없는 구역도 남는다
#   • 4시간 묶음 : 시 // 4 * 4
#   • 반대쪽에만 있는 구역 : ~info['구역'].isin(...)
#   • 피벗 표의 합계도 117이어야 한다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import pandas as pd
import plotly.express as px

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)
info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")       # 구역, 작업, 인원

# 여기에 코드를 작성하세요
