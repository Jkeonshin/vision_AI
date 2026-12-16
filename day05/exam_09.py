# 슬라이드 21. 실습 - 카메라×시간 매트릭스
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 카메라 3대 × 시간 5칸 점수표를 표 형식으로 출력
#   ② 카메라별 평균: 한 줄(행)을 꺼내 평균, 소수점 첫째 자리
#   ③ 시간대별 합계: 같은 칸(열)을 카메라마다 더한다
#
#   확인: CAM03 평균 41.6, 13시 합계 231

scores = [[15, 22, 18, 35, 78],   # CAM01
          [10, 15, 12, 28, 65],   # CAM02
          [20, 30, 25, 45, 88]]   # CAM03
cams = ["CAM01", "CAM02", "CAM03"]
hours = ["09시", "10시", "11시", "12시", "13시"]

# ① 카메라 3대 × 시간 5칸 점수표를 표 형식으로 출력
# (2) 표 형식 출력
header = "     "
for h in hours:
    header += f" {h}"
print(header)
for i in range(len(scores)):
    line = cams[i]
    for v in scores[i]:
        line += f" {v:>3}"
    print(line)

# (3) 카메라별 평균 (줄 단위)
for i in range(len(scores)):
    row = scores[i]
    print(f"{cams[i]}: 평균 {sum(row) / len(row):.1f}")

# # (4) 시간대별 합계 (칸 단위)
for j in range(len(hours)):
    total = 0
    for i in range(len(scores)):
        total += scores[i][j]
    print(f"{hours[j]} 합계 {total}")

