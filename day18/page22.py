import pandas as pd
import csv

df = pd. read_csv("data/events.csv", encoding="utf-8-sig",
                  dtype={"작업자번호": str}, parse_dates=["시각"])

by_pandas = df.groupby("구역").size().to_dict()

by_loop = {}
with open("data/events.csv", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        zone = row["구역"]
        by_loop[zone] = by_loop.get(zone, 0) + 1

print(by_pandas)
print(by_loop)