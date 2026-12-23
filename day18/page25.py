# import pandas as pd

# df = pd.read_csv(
#     "data/events.csv",
#     encoding="utf-8-sig",
#     dtype={"작업자번호": str},
#     parse_dates=["시각"]
# )

# info = pd.read_csv(
#     "data/zone_info.csv",
#     encoding="utf-8-sig"
# )

# print(df.columns.tolist())
# print(info.columns.tolist())


# count = df.groupby("구역").size().reset_index(name="건수")
# table = count.merge(info, on="구역", how="left")           # 왼쪽 표를 모두 남긴다
# print(table)

# table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)
# print(table)

# print(table.to_string(index=False))
# print("짝이 없는 구역:", table.loc[table["인원"].isna(), "구역"].tolist())
# print("inner로 합치면:", count.merge(info, on="구역")["건수"].sum(), "건")   # 줄어든다


# # import pandas as pd
 
# # df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
# #                  dtype={"작업자번호": str}, parse_dates=["시각"])
# # info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")        # 구역, 작업, 인원
# # count = df.groupby("구역").size().reset_index(name="건수")
 
# # table = count.merge(info, on="구역", how="left")           # 왼쪽 표를 모두 남긴다
# # table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)
# # print(table.to_string(index=False))
# # print("짝이 없는 구역:", table.loc[table["인원"].isna(), "구역"].tolist())
# # print("inner로 합치면:", count.merge(info, on="구역")["건수"].sum(), "건")   # 줄어든다


import pandas as pd


df=pd.DataFrame({'dept':['a','b','a','a','b','a']
              ,'kind':['p1','p2','p2','p2','p2','p2']
              ,'value':[100,200,100,20,30,50]})


result = pd.pivot_table(data=df, index = 'dept', columns = 'kind', values = 'value', aggfunc='mean', fill_value=0, margins=True, margins_name='총계')
print(result)

'''
 df.groupby(['dept', 'kind']['value']).mean()
'''