# 카메라별 감지 기록(O=착용, X=미착용)과 이벤트 목록
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}


def count_violations(detections):             # ① 미착용 프레임 수를 센다.
    count = 0                                 # 위반 횟수를 0부터 시작한다.
    for result in detections:                 # 한 프레임씩 확인한다.
        if result == "X":                     # 미착용이면
            count += 1                        # 위반 횟수를 1 늘린다.
    return count                              # 전체 위반 횟수를 돌려준다.


def find_alert_frames(detections, n=3):       # ② 기본 알림 기준은 3연속이다.
    frames = []                               # 알림이 발생한 프레임 번호를 담는다.
    streak = 0                                # 현재 구간의 연속 위반 횟수다.
    for i, result in enumerate(detections):   # 인덱스와 감지 결과를 함께 꺼낸다.
        frame = i + 1                         # 첫 프레임 번호는 1이다.
        if result == "X":
            streak += 1                       # 연속 위반 횟수를 늘린다.
            if streak == n:                   # 한 구간에서 처음 n회가 된 순간만 기록한다.
                frames.append(frame)          # 예를 들어 XXXX는 3연속 기준으로 3만 기록한다.
        else:
            streak = 0                        # 착용하면 연속 기록이 끊긴다.
    return frames                             # 알림이 없으면 빈 리스트를 돌려준다.


def count_by(events, key):                    # ③ 지정한 키의 값별로 건수를 센다.
    counts = {}                               # 집계 결과를 담을 딕셔너리다.
    for event in events:                      # 이벤트를 하나씩 꺼낸다.
        value = event[key]                    # 예를 들어 key가 type이면 유형을 꺼낸다.
        counts[value] = counts.get(value, 0) + 1  # 처음 나온 값은 0에서 시작한다.
    return counts                             # 값별 건수를 돌려준다.


def summarize(name, detections, events):       # ④ 세 함수의 결과를 세 줄로 정리한다.
    total = len(detections)                   # 전체 프레임 수를 구한다.
    violations = count_violations(detections)  # 위반 프레임 수를 구한다.
    rate = violations / total * 100 if total else 0  # 기록이 비어 있으면 0%로 처리한다.
    alerts = find_alert_frames(detections)    # 기본 기준인 3연속 알림을 찾는다.
    counts = count_by(events, "type")         # 이벤트를 유형별로 집계한다.
    return [
        f"[{name}] 위반 {violations}/{total}프레임 ({rate:.0f}%)",
        f"  연속 알림 프레임: {alerts}",
        f"  유형별 건수: {counts}",
    ]


if __name__ == "__main__":                    # 파일을 직접 실행할 때만 출력한다.
    for name, (detections, events) in cams.items():  # 두 카메라를 차례로 처리한다.
        for line in summarize(name, detections, events):
            print(line)                       # 요약을 한 줄씩 출력한다.

    frames = find_alert_frames(cams["CAM03"][0], n=2)  # CAM03만 2연속 기준으로 다시 계산한다.
    print("CAM03 2연속 기준:", frames)
