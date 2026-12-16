
# 실습. 카메라·시간대 통계
# 목표: 이벤트 데이터를 카메라별·시간대별·카메라유형으로 집계한다

# 문제
# 문제 시각, 카메라, 유형, 점수 이벤트 6건을 네 가지 기준으로 집계하라.
# 데이터 events 09:05, CAM01, 정상, 25, ... 6건
# 출력
# ① 카메라별: 카메라: 건수
# ② 시간대별: 09시: 건수, ... 시각의 앞 두 글자
# ③ 카메라마다 CAM01: 유형: 건수 카메라 유형 건수의 2단계 집계
# ④ 카메라별 최고 점수: 카메라: 점수
# 출력 예 일부
# 시간대별: 09시: 3, 10시: 2, 11시: 1
# CAM03: {위험: 2}

# 힌트
#  for t, cam, kind, score in events: 로
# 네 값을 한 번에
# • 시간대 t:2 시 2일차 슬라이싱
# • 2단계 집계: 안쪽 딕셔너리가 없으면 먼저
# 만든다 if cam not in matrix:
# matrixcam
# • 그다음 matrixcamkind
# matrixcam.getkind, 0 1
# • 최고 점수: score top.getcam, 0 이
# 면 바꾼다


events = [("09:05", "CAM01", "정상", 25), ("09:15", "CAM03", "위험", 78),
          ("09:40", "CAM01", "PPE미착용", 60), ("10:20", "CAM01", "위험", 82),
          ("10:45", "CAM02", "정상", 30), ("11:10", "CAM03", "위험", 91)]

          
cam_count = {}
hour_count = {}
matrix = {}
top = {}

for t, c , status , score in events:
    cam_count[c] = cam_count.get(c, 0) + 1
    hour = t[:2] + "시"
    hour_count[hour] = hour_count.get(hour, 0) + 1
    print(hour)
    if c not in matrix:
        matrix[c]={}
    matrix[c][status] = matrix[c].get(status, 0) + 1
    if score > top.get(c, 0):
        top[c] = score

print(f"카메라별:{cam_count}")
print(f"시간대별:{hour_count}")
for c,s in matrix.items():
    print(f"{c}:{s}")

print(f"카메라별 최고 점수:{top}")
