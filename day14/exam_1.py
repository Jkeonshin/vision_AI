# ■ 문제  주간 사진에서 조끼와 비슷한 색을 마스크로 추출하고, 조끼 영역이 얼마나 잡혔는지 확인한다
# ■ 출력 예
#   조끼 H 13 S 222 V 242
#   전체 1560픽셀 (2.03%)
#   조끼 영역 100%
#   바닥 영역 0%
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# 사용할 것 cv2.cvtColor(BGR2HSV), cv2.inRange, np.array · cv2.bitwise_and(mask=), cv2.countNonZero · 슬라이싱 [y1:y2,
# x1:x2], cv2.imwrite, f-string
# ① 사진을 HSV로 바꾸고 조끼 픽셀㏙x㚍70, y㚍140㏚의 H, S, V 출력
# ② 하한 [5, 120, 120], 상한 [20, 255, 255]로 마스크 만들기
# ③ 전체에서 찾은 픽셀 수와 화면 비율% 출력
# ④ 작업자 1 조끼와 바닥 영역에서 잡힌 비율을 각각 출력
# ⑤ 원본에서 찾은 색만 남긴 그림을 vest_only.png로 저장


from pathlib import Path                                                 # 파일 위치를 기준으로 경로를 만들기 위해 사용한다.

import numpy as np                                                       # HSV 범위를 배열로 만들기 위해 사용한다.
import cv2                                                               # 이미지를 읽고 색을 추출하기 위해 사용한다.

# 주어진 데이터
script_dir = Path(__file__).resolve().parent                             # exam_1.py가 있는 폴더의 절대 경로를 구한다.
image_path = script_dir.parent.parent / "data" / "cctv_day.png"          # 프로젝트의 data 폴더에서 주간 사진을 찾는다.
img = cv2.imread(str(image_path))                                        # 주간 사진을 BGR 이미지로 읽는다.
if img is None:                                                          # 사진을 읽지 못했는지 확인한다.
    raise FileNotFoundError(f"이미지를 읽을 수 없습니다: {image_path}")       # 문제가 생긴 이미지 경로를 알려준다.
vest_box = (60, 120, 80, 170)                                             # 작업자 1 조끼의 (x1, y1, x2, y2)를 지정한다.
floor_box = (20, 215, 150, 235)                                           # 바닥 영역의 (x1, y1, x2, y2)를 지정한다.

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                                # BGR 사진을 HSV 색 공간으로 변환한다.
h, s, v = hsv[140, 70]                                                    # y=140, x=70에 있는 조끼 픽셀의 HSV를 꺼낸다.
print(f"조끼 H {h} S {s} V {v}")                                         # 조끼 픽셀의 H, S, V 값을 출력한다.

lower = np.array([5, 120, 120], dtype=np.uint8)                           # 조끼 색으로 인정할 HSV 최솟값을 정한다.
upper = np.array([20, 255, 255], dtype=np.uint8)                          # 조끼 색으로 인정할 HSV 최댓값을 정한다.
mask = cv2.inRange(hsv, lower, upper)                                    # 범위에 들어간 픽셀만 255로 표시한다.

matched = cv2.countNonZero(mask)                                          # 전체 마스크에서 255인 픽셀 수를 센다.
print(f"전체 {matched}픽셀 ({matched / mask.size:.2%})")                  # 전체 픽셀 중 검출된 비율을 소수 둘째 자리까지 출력한다.

for label, (x1, y1, x2, y2) in (("조끼", vest_box), ("바닥", floor_box)):   # 조끼와 바닥 영역을 차례로 확인한다.
    region = mask[y1:y2, x1:x2]                                           # 마스크에서 해당 영역의 행과 열을 잘라낸다.
    ratio = cv2.countNonZero(region) / region.size                       # 영역의 전체 픽셀 중 검출된 비율을 계산한다.
    print(f"{label} 영역 {ratio:.0%}")                                    # 영역별 검출 비율을 정수 퍼센트로 출력한다.

vest_only = cv2.bitwise_and(img, img, mask=mask)                          # 마스크가 255인 위치의 원본 색만 남긴다.
output_path = script_dir / "vest_only.png"                               # 결과 이미지를 이 스크립트 옆에 저장한다.
if not cv2.imwrite(str(output_path), vest_only):                         # PNG 파일을 정상적으로 저장했는지 확인한다.
    raise OSError(f"이미지를 저장할 수 없습니다: {output_path}")             # 저장에 실패하면 파일 경로를 알려준다.
