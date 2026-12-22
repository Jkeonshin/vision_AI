"""13일차 종합실습 ④  탐지 박스 복원과 위험구역 침범 판정."""
import os
from pathlib import Path
import cv2

# Cursor의 실행 폴더가 달라져도 같은 원본을 읽는다.
work = Path(__file__).resolve().parents[1]
data = work.parent / "data"
if not data.is_dir():
    data = work / "data"
source = data / "cctv_day.png"
if not source.is_file():
    source = work / "inputs" / "cctv_day.png"

img = cv2.imread(str(source))                       # 원본은 가로 320, 세로 240
if img is None:
    raise FileNotFoundError(source)

# 주어진 데이터에서 box의 뒤 두 숫자는 끝 좌표가 아니라 너비와 높이다.
DETECT_W = 640
danger = (180, 130, 310, 225)
detections = [
    {"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},
    {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},
    {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},
    {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},
    {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)},
]

# ── 여기부터 풀이 ──
height, width = img.shape[:2]                      # 배열은 세로, 가로 순서로 읽는다.
scale = DETECT_W / width                           # 640 ÷ 320 = 2배로 확대된 화면
zx1, zy1, zx2, zy2 = danger                        # 위험구역의 왼쪽 위와 오른쪽 아래
folder = Path(__file__).resolve().parent / "data/evidence" / "practice04"
os.makedirs(folder, exist_ok=True)                 # 다른 실습에서 자른 사진과 섞이지 않도록 분리한다.
intrusions = 0                                     # 침범한 사람만 누적한다.
results = []                                       # 마지막에 그림을 그릴 때 쓸 판정 결과

for i, det in enumerate(detections, start=1):      # 중간에 제외해도 원래 탐지 번호를 유지한다.
    # ① 신뢰도와 종류를 먼저 걸러 불필요한 자르기를 피한다.
    if det["score"] < 0.5:                         # 정확히 0.5인 사람은 통과한다.
        print(f"탐지 {i} 제외: 신뢰도 낮음 ({det['score']})")
        continue
    if det["label"] != "사람":                     # 설비는 작업자 수에 포함하지 않는다.
        print(f"탐지 {i} 제외: 사람 아님 ({det['label']})")
        continue

    # ② 시작점에 너비와 높이를 더해 끝점을 구한 후 원본 크기로 되돌린다.
    x, y, w, h = det["box"]
    x1 = round(x / scale)                          # 2번의 왼쪽은 380 ÷ 2 = 190
    y1 = round(y / scale)                          # 2번의 위쪽은 296 ÷ 2 = 148
    x2 = round((x + w) / scale)                    # 2번의 오른쪽은 (380 + 36) ÷ 2 = 208
    y2 = round((y + h) / scale)                    # 2번의 아래쪽은 (296 + 136) ÷ 2 = 216

    # ③ 화면 밖은 잘라낸다. 5번의 끝점 (340, 260)은 (320, 240)이 된다.
    x1, x2 = max(0, x1), min(width, x2)
    y1, y2 = max(0, y1), min(height, y2)
    if x1 >= x2 or y1 >= y2:                       # 화면과 겹치지 않으면 저장할 픽셀이 없다.
        print(f"탐지 {i} 제외: 화면 밖")
        continue

    crop = img[y1:y2, x1:x2]                       # 행(y)부터 자른다. 끝점은 포함하지 않는다.
    path = folder / f"person_{i}.png"
    if not cv2.imwrite(str(path), crop):           # 저장이 실패하면 경로를 바로 확인한다.
        raise OSError(path)

    # ④ 발을 직접 찾는 대신 잘린 박스의 아래쪽 가운데를 발 위치로 가정한다.
    fx = (x1 + x2) // 2                            # 2번은 (190 + 208) // 2 = 199
    fy = y2                                        # 박스의 아래 경계이므로 5번은 240도 가능하다.
    if zx1 <= fx <= zx2 and zy1 <= fy <= zy2:      # 가로와 세로가 모두 범위 안이어야 한다.
        status = "침범"
        intrusions += 1
    else:
        status = "정상"
    print(f"탐지 {i}: {(x1, y1, x2, y2)} 발 {(fx, fy)} {status}")
    results.append((i, x1, y1, x2, y2, fx, fy, status))

# ⑤ 관리자 보고
print(f"[관리자 보고] 위험구역 안 작업자 {intrusions}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")

# 추가 확인용 그림 — 원본과 증거 사진에는 선을 그리지 않는다.
view = cv2.resize(img, (width * 3, height * 3), interpolation=cv2.INTER_NEAREST)
view = cv2.copyMakeBorder(view, 0, 12, 0, 12, cv2.BORDER_CONSTANT)  # 끝 경계의 점도 보이게 한다.
cv2.rectangle(view, (zx1*3, zy1*3), (zx2*3, zy2*3), (0, 215, 255), 4)
for i, x1, y1, x2, y2, fx, fy, status in results:
    color = (35, 35, 255) if status == "침범" else (110, 240, 30)
    cv2.rectangle(view, (x1*3, y1*3), (x2*3, y2*3), color, 4)
    cv2.circle(view, (fx*3, fy*3), 10, (0, 0, 0), -1)
    cv2.circle(view, (fx*3, fy*3), 7, color, -1)
    pos = (x1*3, max(26, y1*3 - 8))
    cv2.putText(view, f"#{i}", pos, cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 6)
    cv2.putText(view, f"#{i}", pos, cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
if not cv2.imwrite(str(folder / "inspection_result.png"), view):
    raise OSError("판정 결과 그림 저장 실패")
