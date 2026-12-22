# practice_student/event_lookup.py 파일의 '할 일'을 순서대로 푸는 코드를 '여기에 코드를 작성하세요' 아래에 작성해 줘.
# 입력 설명: events_raw.csv의 열은 이벤트ID, 발생시각, 구역, 유형, 작업자번호, 신뢰도, 사진이다. 작업자번호는 앞자리 0이 있는 글자다.
# 조건 1. 다음만 사용해: 함수, if / elif / else, return / df.loc[조건, 열], iloc, len / str.strip, str.upper, pd.isna
# 조건 2. 이 밖의 라이브러리나 문법은 쓰지 마. 주어진 데이터 부분은 고치지 마.
# 조건 3. 출력은 파일의 '출력 예'와 같은 모양으로 해 줘.
# 조건 4. 주석은 달지 마. 주석은 내가 직접 단다.

from pathlib import Path
import pandas as pd

# 주어진 데이터
df = pd.read_csv(Path(__file__).resolve().parent / "data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
event_inputs = ["E0001", " e0009 ", "E0019", "E0063", "E9999"]
worker_inputs = [3, "0052", "0099"]

# 여기에 코드를 작성하세요
def display_value(value):
    if pd.isna(value):
        return "미입력"
    if value.strip() == "":
        return "미입력"
    return value.strip()


def find_event(event_id): # event_inputs[0] => E0001
    event_id = event_id.strip().upper()
    rows = df.loc[df["이벤트ID"] == event_id, ["발생시각", "구역", "유형"]]

    if len(rows) == 0:
        return event_id + ": 기록 없음"

    row = rows.iloc[0]
    result = event_id + ": " + display_value(row["발생시각"]) # '' -> 미입력
    result = result + " / " + display_value(row["구역"])     # result에다 넘김 
    result = result + " / " + display_value(row["유형"])

    if len(rows) >= 2:
        result = result + " (중복 " + str(len(rows)) + "행)"
    return result


def collect_ids(rows, index, ids):  #작업자 , 이벤트 ID , 0 , []
    if index == len(rows):
        return ids

    event_id = rows.iloc[index]
    if event_id in ids:
        return collect_ids(rows, index + 1, ids)
    return collect_ids(rows, index + 1, ids + [event_id])


def find_worker(number):    # worker_inputs[0] => 3
    number = str(number).strip()
    if len(number) < 4:
        number = "0" * (4 - len(number)) + number #0003

    rows = df.loc[df["작업자번호"] == number, "이벤트ID"]
    if len(rows) == 0:
        return "작업자 " + number + ": 기록 없음"

    ids = collect_ids(rows, 0, [])
    return "작업자 " + number + ": " + str(len(ids)) + "건 " + str(ids)


print(find_event(event_inputs[0]))
print(find_event(event_inputs[1]))
print(find_event(event_inputs[2]))
print(find_event(event_inputs[3]))
print(find_event(event_inputs[4]))

print(find_worker(worker_inputs[0]))
print(find_worker(worker_inputs[1]))
print(find_worker(worker_inputs[2]))
