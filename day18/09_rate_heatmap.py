import os
import pandas as pd
import plotly.express as px
# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)
info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")       # 구역, 작업, 인원

count = df.groupby("구역").size().reset_index(name="건수")

table = count.merge(info, on="구역", how="left")       # 왼쪽(건수)을 모두 남긴다
table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)

# result = count['건수'].rank()
# print(count['건수'])
table["건수 순위"] = table["건수"].rank(ascending=False).astype(int)

known = table[table["인원"].notna()
                   ].sort_values("10명당", ascending=False)

print(known[["구역", "작업", "인원", "건수", "건수 순위", "10명당"]].to_string(index=False))
print("인원 정보 없음:", table.loc[table["인원"].isna(), "구역"].tolist())
print("이벤트 없음:", info.loc[~info["구역"].isin(count["구역"]), "구역"].tolist())
start = df["시각"].dt.hour // 4 * 4                    # 0, 4, 8, ... 20
df["시간대"] = start.map(lambda h: f"{h:02d}~{h + 3:02d}시")

pivot = df.pivot_table(index="구역", columns="시간대", values="이벤트ID", aggfunc="count", fill_value=0)
print(pivot.to_string())

fig = px.imshow(pivot, text_auto=True, color_continuous_scale="Blues", title="구역·시간대별 이벤트 건수")
path = os.path.join(FOLDER, "heatmap.html")
fig.write_html(path)
print("피벗 합계:", int(pivot.to_numpy().sum()), "/ 저장:", os.path.exists(path))
print("정리: A구역은 인원이 많아 건수도 많다. 인원으로 나누면 C구역이 가장 높다.")