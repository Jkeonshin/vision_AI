
def count_violations(detections):
    count = 0
    for x in detections:
        if x == "X":
            count += 1
    return count
    #detections.count("X")

def find_alert_frames(detections, n=3):
    frames = []
    streak = 0
    #OOOXOOXXXOOOOXXOOOOO
    for i in range(len(detections)):
    #for i in range(20)
        #i=6 #7 #8
        frame = i + 1 #i=8 frame==9
        if detections[i] == "X":
            streak += 1
            if streak == n:
                frames.append(frame)
        else:
            streak=0
    return frames

def count_by(events, key):
    counts = {}
    for e in events:
        counts[e[key]] = counts.get(e[key], 0) +1
    return counts

def summarize(name, detections, events):
    v = count_violations(detections)
    rate = v / len(detections) * 100 if detections else 0  # 빈 기록도 처리한다.
    return [
        f"[{name}] 위반 {v}/{len(detections)}프레임 ({rate:.0f}%)",
        f" 연속 알림 프레임: {find_alert_frames(detections)}",
        f" 유형별 건수: {count_by(events, 'type')}",  # 이벤트를 유형별로 묶어 센다.
    ]


cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}

if __name__ == "__main__":
    for cam, (frames, events) in cams.items():
        for line in summarize(cam, frames, events):
            print(line)
    print("CAM03 2연속 기준:", find_alert_frames(cams["CAM03"][0], n=2))
