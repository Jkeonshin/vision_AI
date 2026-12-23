# 종합실습①. 집계함수모음
# 목표: 기간· 구역· 유형으로고르는함수와세는함수를나눠만들고, 결과가없을때도같은모양의표를돌
# 려준다

# ■사용할것
# 함수, 기본값None, return
# pd.Timestamp, pd.Timedelta, groupby, reindex
# reset_index, sort_values, if __name__ == '__main__'
# ■할일
# ① filter_events(df, start, end, zone, kind) : 준조건만적용해행고르기
# ② count_by(df, column) : 열이름을받아많은순서의'건수' 표반환
# ③ count_by_hour(df) : 0~23시24줄표반환
# ④ 어떤조건이든목록건수와두표의합계가같은지확인
# ⑤ 결과가없는조건을넣어도에러없이빈표와0이나오는지확인
# ⑥ 시험코드는파일을직접실행할때만동작하게하기




# ── 출력 예──
# 오전조 57건: 안전모 미착용· 위험구역 침범 27건 동점 (47.4%)
# 오후조 47건: 위험구역 침범 21건 (44.7%)
# 야간조 13건: 안전모 미착용· 위험구역 침범 6건 동점 (46.2%)
# 그래프 합계: 117 / 전체: 117 / 저장: True
# 정리: 야간조는 13건뿐이라 한두 건만 달라져도 비율이 크게 바뀐다.


#주어진데이터 
import os
import pandas as pd  # 날짜 처리와 표 집계를 위해 pandas를 불러온다.
import plotly.express as px

df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)
ORDER = ["오전조", "오후조", "야간조"]
COLORS = {"안전모 미착용": "#5B75F5", "위험구역 침범": "#F2992E", "출입 미승인": "#2E9E7A", "유형 미상": "#B8BDC9"}

hours = df["시각"].dt.hour  # 각 이벤트의 시각에서 시간만 가져온다.
df["근무조"] = "야간조"  # 모든 이벤트를 먼저 야간조로 지정한다.
df.loc[(hours >= 6) & (hours <= 13), "근무조"] = "오전조"  # 6시부터 13시까지를 오전조로 지정한다.
df.loc[(hours >= 14) & (hours <= 21), "근무조"] = "오후조"  # 14시부터 21시까지를 오후조로 지정한다.

table = df.groupby(["근무조", "유형"]).size().reset_index(name="건수")  # 근무조와 유형별 이벤트 건수를 집계한다.

# result = table.groupby("근무조").agg(건수=('건수', 'sum'))
# print(result)

table["합계"] = table.groupby("근무조")["건수"].transform("sum")
# print(table[['근무조','합계']])




# table["비율"] = table["건수"] / table.groupby("근무조")["건수"].transform("sum") * 100  # 각 근무조 안에서 유형별 비율을 계산한다.

# fig = px.bar(table, x="근무조", y="건수", color="유형", text="건수", barmode="group", category_orders={"근무조": ORDER}, color_discrete_map=COLORS, title="근무조별 이벤트 유형 비교")  # 근무조별 유형 막대그래프를 만든다.
# output_path = os.path.join(FOLDER, "shift_type_bar.html")  # 그래프 HTML 파일의 저장 경로를 만든다.
# fig.write_html(output_path)  # 그래프를 HTML 파일로 저장한다.
# for shift in ORDER:  # 오전조·오후조·야간조 순서로 결과를 확인한다.
#     shift_table = table[table["근무조"] == shift]  # 현재 근무조의 유형별 집계만 선택한다.
#     shift_total = int(shift_table["건수"].sum())  # 현재 근무조의 전체 건수를 계산한다.
#     max_count = int(shift_table["건수"].max())  # 현재 근무조에서 가장 큰 유형 건수를 찾는다.
#     leaders = shift_table[shift_table["건수"] == max_count]  # 가장 큰 건수와 같은 유형을 모두 선택한다.
#     leader_names = " · ".join(leaders["유형"].tolist())  # 동점 유형을 가운데점으로 연결한다.
#     leader_ratio = float(leaders.iloc[0]["비율"])  # 1위 유형의 비율을 가져온다.
#     tie_text = " 동점" if len(leaders) > 1 else ""  # 1위 유형이 여러 개일 때만 동점 문구를 붙인다.
#     print(f"{shift} {shift_total}건: {leader_names} {max_count}건{tie_text} ({leader_ratio:.1f}%)")  # 근무조별 1위 유형과 비율을 출력한다.
# print(f"그래프 합계: {int(table['건수'].sum())} / 전체: {len(df)} / 저장: {os.path.exists(output_path)}")  # 그래프 건수 합계와 전체 건수와 저장 여부를 확인한다.
# print("정리: 야간조는 13건뿐이라 한두 건만 달라져도 비율이 크게 바뀐다.")  # 건수가 적은 근무조의 비율 해석에 주의할 점을 출력한다.

