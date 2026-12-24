import event_stats as es                         # 같은 폴더의 event_stats.py
 
events = es.load_events("data/events.csv")       # 읽기
part = es.filter_events(events, zone="B구역")    # 고르기 : 준 조건만 적용
print("전체", len(events), "건 → B구역", len(part), "건")
 
by_kind = es.count_by(part, "유형")              # 세기 : 열 이름을 주면 많은 순서로
print(by_kind.to_string(index=False))
 
by_hour = es.count_by_hour(part)                 # 세기 : 0~23시, 늘 24줄
print("시간표", len(by_hour), "줄, 합계", by_hour["건수"].sum(), "건")