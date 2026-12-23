import json
import pandas as pd
result = ''
with open('data/access_summary.json', encoding='utf-8-sig') as fr:
    result = json.load(fr)

#for zone, value in result['구역별'].items():

for zone,value in result['구역별'].items():
    print(zone, value)


prin
