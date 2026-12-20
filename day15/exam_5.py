# 마스크 만들기부터 면적 기준까지를 함수 하나로 묶고, 상태가 다른 사진 3장에 같은 설정을 적용한다
# 문제
# 사용할 것 def, 기본값 매개변수, return · cv2.inRange, cv2.morphologyEx, cv2.findContours · 리스트 append, 딕셔너리, for문
# ① findregions(img, minarea=100) 함수 : 조끼 색 마스크 OPEN 3 CLOSE 5 윤곽선
# ② 면적 기준을 통과한 영역을 box: x, y, w, h, area: 넓이 리스트로 반환
# ③ 주간·잡음·주황 설비 사진에 적용해 영역 수와 박스 출력
# ④ 주간과 잡음 사진의 박스가 같은지 True / False로 확인
# ⑤ 조끼가 아닌 영역이 나온 사진과 그 이유를 한 줄로 출력
# 확인: 세 사진 모두 2개 잡음이 있어도 박스가 같고, orange의 하나는 설비 덮개다

# ■ 출력 예
#   day 2 개 [(190, 160, 16, 35), (60, 120, 20, 50)]
#   noise 2 개 [(190, 160, 16, 35), (60, 120, 20, 50)]
#   orange 2 개 [(245, 165, 40, 20), (60, 120, 20, 50)]
#   주간과 잡음 사진의 박스가 같은가: True
#   확인: orange의 (245, 165) 영역은 사람이 아니라 조끼와 색이 비슷한 설비 덮개다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path  # 실행 위치가 바뀌어도 사진 경로를 찾는다.

import numpy as np  # HSV 범위와 커널을 배열로 만든다.
import cv2  # 색을 추출하고 윤곽선을 찾는다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 위의 data 폴더를 찾는다.
photos = {name: data / f"cctv_{name}.png" for name in ("day", "noise", "orange")}  # 이름별로 사진 경로를 연결한다.
LOWER = np.array([5, 120, 120])  # 주황색으로 보는 색상, 채도, 밝기의 하한이다.
UPPER = np.array([20, 255, 255])  # 세 사진에 같은 상한을 적용한다.


def findregions(img, minarea=100):                                        # 면적 기준을 통과한 색 영역을 찾는다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                            # 사진을 HSV로 바꿔 조끼 색을 비교한다.
    mask = cv2.inRange(hsv, LOWER, UPPER)                                 # 주어진 조끼 색 범위에 속하는 픽셀을 표시한다.
    open_kernel = np.ones((3, 3), dtype=np.uint8)                         # 작은 흰 점을 없앨 3×3 커널을 만든다.
    close_kernel = np.ones((5, 5), dtype=np.uint8)                        # 작은 구멍을 메울 5×5 커널을 만든다.
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, open_kernel)           # 먼저 OPEN을 적용해 흩어진 흰 점을 제거한다.
    cleaned = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, close_kernel)      # 이어서 CLOSE를 적용해 영역 안쪽의 구멍을 메운다.
    contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 정리한 마스크의 바깥 윤곽선을 찾는다.

    regions = []                                                         # 기준을 통과한 영역들을 담는다.
    for contour in contours:                                             # 윤곽선을 하나씩 확인한다.
        area = cv2.contourArea(contour)                                    # 각 윤곽선 내부의 넓이를 구한다.
        if area >= minarea:                                               # 넓이가 주어진 기준 이상인 영역만 남긴다.
            box = cv2.boundingRect(contour)                                # 영역을 감싸는 사각형의 x, y, 너비, 높이를 구한다.
            regions.append({"box": box, "area": area})                     # 박스와 넓이를 딕셔너리로 담는다.
    return regions                                                        # 검출 영역의 리스트를 반환한다.


boxes_by_photo = {}                                                       # 비교할 박스 목록을 사진별로 보관한다.
for name, filename in photos.items():                                     # 주어진 세 사진을 순서대로 확인한다.
    img = cv2.imread(str(filename))                                           # 주어진 경로에서 사진을 읽는다.
    if img is None:                                                       # 사진을 읽지 못했는지 확인한다.
        raise FileNotFoundError(f"사진을 읽을 수 없습니다. {filename}")     # 읽지 못한 파일명을 알린다.
    regions = findregions(img)                                            # 세 사진 모두 기본 면적 기준 100을 사용한다.
    boxes = [region["box"] for region in regions]                          # 출력과 비교에 사용할 박스만 꺼낸다.
    boxes_by_photo[name] = boxes                                          # 사진 이름과 박스 목록을 연결한다.
    print(f"{name} {len(regions)} 개 {boxes}")                             # 사진 이름, 영역 수, 박스 목록을 출력한다.

same_boxes = sorted(boxes_by_photo["day"]) == sorted(boxes_by_photo["noise"])  # 검출 순서와 관계없이 좌표가 같은지 비교한다.
print(f"주간과 잡음 사진의 박스가 같은가: {same_boxes}")                    # 박스 비교 결과를 True 또는 False로 출력한다.
if (245, 165, 40, 20) in boxes_by_photo["orange"]:  # 사진에서 확인한 덮개 위치와 박스가 일치하는지 본다.
    print("확인: orange의 (245, 165) 영역은 사람이 아니라 조끼와 색이 비슷한 설비 덮개다.")  # 주어진 사진에서 색만으로 잘못 잡힌 영역을 설명한다.
