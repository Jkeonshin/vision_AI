# 실습. 카메라 ID별 횟수 누적
# 목표: 이벤트에서 카메라별·작업자별 통계를 keys/values/items로 만든다
# 조건
# ① 카메라, 이름, 점수 이벤트에서 카메라별 건수를 센다
# ② items로 CAM : 건 출력
# ③ keys로 카메라 목록, values의 합으로 총: 건
# # 확인: 총 4건

events = [("CAM01", "김안전", 30),
          ("CAM03", "이작업", 65),
          ("CAM01", "박관리", 78),
          ("CAM02", "김안전", 82)]

# (1) 카메라별 이벤트 수
cam_counts = {}
for cam, name, score in events:
    cam_counts[cam] = cam_counts.get(cam, 0) + 1

# (2) items()로 출력
for cam, cnt in cam_counts.items():
    print(f"{cam}: {cnt}건")

# (3) keys / values
print("카메라 목록:", list(cam_counts.keys()))
print(f"총: {sum(cam_counts.values())}건")