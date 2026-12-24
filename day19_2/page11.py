import pandas as pd
import event_stats as es
events = es.load_events("data/events.csv")

print(events.info())

print(type('2026-11-02'))
print(type(pd.Timestamp('2026-11-02')))

a = pd.Timestamp('2026-11-02')

print(a.year)

# end = pd.Timestamp("2026-11-06")
# print("종료일의 실제 값:", end)                  # 그날 0시
# wrong = events[(events["시각"] >= start) & (events["시각"] <= end)]
# right = events[(events["시각"] >= start) & (events["시각"] < end + pd.Timedelta(days=1))]
# print("<= 종료일:", len(wrong), "건, 마지막", wrong["시각"].max())
# print("< 종료일 + 하루:", len(right), "건, 마지막", right["시각"].max())
# print("빠진 기록:", len(right) - len(wrong), "건")