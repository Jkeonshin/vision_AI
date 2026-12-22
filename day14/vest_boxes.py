from pathlib import Path                                               # 실행 파일 기준으로 이미지 경로를 찾는다.

import numpy as np                                                      # HSV 범위를 배열로 만든다.
import cv2                                                              # 이미지를 읽고 조끼 색 픽셀을 찾는다.

# 주어진 데이터 : 박스 (x, y, 가로, 세로)
data_dir = Path(__file__).resolve().parents[2] / "data"                  # workspace의 data 폴더를 찾는다.
photos = {
    "day": cv2.imread(str(data_dir / "cctv_day.png")),                    # 주간 CCTV 사진을 읽는다.
    "orange": cv2.imread(str(data_dir / "cctv_orange.png")),              # 주황색 설비 덮개가 있는 사진을 읽는다.
}
targets = {"day": [{"label": "사람", "box": (60, 106, 22, 94)},
                   {"label": "사람", "box": (190, 148, 18, 69)},
                   {"label": "설비", "box": (235, 145, 60, 55)}],
           "orange": [{"label": "사람", "box": (60, 106, 22, 94)},
                      {"label": "설비 덮개", "box": (245, 163, 40, 28)}]}


lower = np.array([5, 120, 120], dtype=np.uint8)                           # 조끼 색으로 인정할 HSV 최솟값을 정한다.
upper = np.array([20, 255, 255], dtype=np.uint8)                          # 조끼 색으로 인정할 HSV 최댓값을 정한다.


def vest_color_ratio(mask, box):                                        # 박스의 세로 10~70% 구간에서 색 비율을 구한다.
    x, y, width, height = box                                           # 박스 좌표와 가로·세로 길이를 꺼낸다.
    top = y + round(height * 0.10)                                      # 높이의 10%를 가장 가까운 픽셀로 맞춘다.
    bottom = y + round(height * 0.70)                                   # 높이의 70%를 슬라이스 끝으로 정한다.
    region = mask[top:bottom, x:x + width]                              # 박스의 가로 범위와 세로 구간을 잘라낸다.
    matches = cv2.countNonZero(region)                                  # 잘라낸 영역에서 조끼 색 픽셀을 센다.
    return matches / region.size * 100                                  # 전체 영역에서 조끼 색이 차지하는 백분율을 구한다.


for name, detections in targets.items():                               # 사진별로 주어진 탐지 결과를 확인한다.
    photo = photos[name]                                                # 같은 이름의 사진을 가져온다.
    if photo is None:                                                   # 사진 읽기에 실패했는지 확인한다.
        raise FileNotFoundError(f"cctv_{name}.png 파일을 읽을 수 없습니다.")
    hsv = cv2.cvtColor(photo, cv2.COLOR_BGR2HSV)                         # BGR 이미지를 HSV로 변환한다.
    mask = cv2.inRange(hsv, lower, upper)                                # 조끼 색 범위에 든 픽셀만 표시한다.
    print(name)                                                         # 사진 이름을 먼저 출력한다.

    for detection in detections:                                        # 사진 안의 박스를 하나씩 확인한다.
        label = detection["label"]                                      # 박스의 종류를 가져온다.
        ratio = vest_color_ratio(mask, detection["box"])                # 해당 박스의 조끼 색 비율을 계산한다.
        if ratio >= 60:                                                 # 60% 이상이면 조끼 색이 있다고 판정한다.
            status = "조끼 색 있음"                                     # 기본 판정 문구를 정한다.
            if label != "사람":                                         # 사람이 아닌 대상인지 확인한다.
                status += " ← 색이 비슷한 물체"                        # 비슷한 색을 띠는 물체임을 표시한다.
        elif ratio >= 20:                                               # 20% 이상 60% 미만인 경우다.
            status = "재확인"                                           # 사람이 다시 확인할 대상으로 표시한다.
        else:                                                           # 20% 미만인 경우다.
            status = "조끼 색 없음"                                     # 조끼 색이 없다고 표시한다.
        print(f"{label} {ratio:.0f}% {status}")                           # 종류, 정수로 표시한 비율, 판정을 출력한다.

print(                                                                  # 색만으로 착용을 확정할 수 없는 이유를 보고한다.
    "[관리자 보고] 설비 덮개도 조끼와 같은 색으로 잡힙니다. "
    "색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다."
)


out = Path(__file__).resolve().parent / "data/ratio"  # 비교 그림과 계산 기록을 모은다.
out.mkdir(parents=True, exist_ok=True)  # 결과 폴더를 준비한다.
panels = []  # 두 사진의 비교 화면을 모은다.
log = []  # 반올림하기 전의 실제 픽셀 수를 기록한다.
for name, detections in targets.items():  # 두 사진을 차례로 처리한다.
    photo = photos[name]  # 원본 사진을 가져온다.
    mask = cv2.inRange(cv2.cvtColor(photo, cv2.COLOR_BGR2HSV), lower, upper)  # 주황 마스크를 만든다.
    left = cv2.resize(photo, None, fx=2, fy=2)  # 원본은 보존하고 두 배로 키운다.
    right = np.zeros_like(left)  # 검사 구간의 흰 픽셀을 표시할 검은 화면을 만든다.
    for i, item in enumerate(detections, 1):  # 사진마다 박스에 번호를 매긴다.
        x, y, w, h = item["box"]  # 왼쪽 위 좌표와 폭, 높이를 읽는다.
        a, b = y + round(h * .1), y + round(h * .7)  # 같은 반올림 규칙으로 행 범위를 정한다.
        roi = mask[a:b, x:x+w]  # 끝 행과 끝 열은 포함하지 않는다.
        count = cv2.countNonZero(roi)  # 흰 픽셀의 개수를 센다.
        pct = vest_color_ratio(mask, item["box"])  # 판정에 쓴 비율을 다시 구한다.
        log.append(f"{name} {i} {item['label']} mask[{a}:{b}, {x}:{x+w}] {count}/{roi.size} = {pct:.2f}%")  # 계산을 남긴다.
        right[2*a:2*b, 2*x:2*(x+w)] = cv2.resize(roi, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)[:, :, None]  # 마스크를 두 배로 복사한다.
        cv2.rectangle(left, (2*x-2, 2*y-2), (2*(x+w)+1, 2*(y+h)+1), (255,255,255), 1)  # 탐지 박스 전체를 흰 선으로 그린다.
        for panel in (left, right):  # 두 화면에서 같은 위치를 표시한다.
            cv2.rectangle(panel, (2*x-1, 2*a-1), (2*(x+w), 2*b), (210,235,0), 2)  # 청록색으로 검사 구간을 표시한다.
            tag = f"{i}" if panel is left else f"{i}  {pct:.0f}%"  # 오른쪽에는 비율도 넣는다.
            cv2.putText(panel, tag, (2*x-3, 2*y-10), cv2.FONT_HERSHEY_SIMPLEX, .6, (255,255,255), 2)  # 번호를 적는다.
    row = cv2.hconcat([left, right])  # 원본과 검사 마스크를 나란히 붙인다.
    for offset, title in [(0, name + "  /  box + ROI"), (640, "HSV mask  /  10-70%")]:  # 각 화면의 제목을 정한다.
        cv2.rectangle(row, (offset,0), (offset+639,50), (47,32,20), -1)  # 제목 배경을 칠한다.
        cv2.putText(row, title, (offset+20,34), cv2.FONT_HERSHEY_SIMPLEX, .75, (255,255,255), 2)  # 사진 종류를 표시한다.
    panels.append(row)  # 한 행을 완성한다.
if not cv2.imwrite(str(out / "boxes.png"), cv2.vconcat(panels)):  # 두 행을 한 장으로 저장한다.
    raise OSError(out)  # 저장이 안 되면 폴더 위치를 알려 준다.
(out / "pixels.txt").write_text("\n".join(log) + "\n", encoding="utf-8")  # 다섯 박스의 계산 근거를 저장한다.
