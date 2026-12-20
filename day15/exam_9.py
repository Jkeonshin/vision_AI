
# 같은 작업장의 주간•야간 이미지 비교
# 목표: 같은 구역 설정을 주간과 야간 사진에 적용해, 밝기 보정 전후의 조끼 색 비율을 비교하고 판정의 한계를 보고한다

# 문제
# • 사용할 것
# json.load, 꼭짓점 x 배율, CV2.fillPoly 배열 * 숫자, np.clip, astype(np.uint8)
# cv2.inRange, cv2.morphologyEx, csv.writer, ett

# • 할 일
# @ base_size와 꼭짓점으로 320.640 화면에 같은 구역 경계 표시
# ② 구역 안 조끼 색 비율을 구하는 함수 만들기 (OPEN으로 잡음 제거 포함)
# ③ 주간, 야간, 보정한 야간(밝기 x 3)의 비율 비교 
# @ 보정 후 비율이 주간과 0.5%p 안이면 '주간과 비슷', 아니면 '확인 필요'
# ® orange 사진의 비율을 함께 구해 색만으로 착용을 확정할 수 없는 이유 설명 
# @ 이미지와 compare_log.csV를 저장하고 관리자 보고 두 줄 출력


# 320×240
# 640x480, 같은 구도 # 작업자 없이 주황 설비만: 밝기 보정 배율

# #- 줄력 예 -
# day 320x240 첫 꼭짓점 [180, 130] 조끼 색 4.5%
# night 640x480 첫 꼭짓점 [360, 260] 조끼 색 0.0%
# night_fixed 640x480 첫 꼭짓점 [360, 260] 조끼 색 4.8%
# orange 320x240 첫 꼭짓점 [180, 130] 조끼 색 6.5%
# 보정 결과: 주간과 비슷 (차이 0.3%p)
# [관리자 보고]
# 야간은 보정 전 0.0%에서 보정 후 4.8%로 주간(4.5%)과 비슷해졌습니다. 야간 화면은 밝기 보정이 필요합니다.
# 작업자가 없는 사진도 6.5%로 나왔습니다. 주황색 설비 때문이므로 색 비율만으로 조끼 착용을 확정할 수 없습니다.

import os
import csv
import json
import numpy as np
import cv2

# 주어진 데이터
FOLDER = os.path.join("safety_note", "day15")
day = cv2.imread("data/cctv_day.png")                  # 320×240
night = cv2.imread("data/cctv_night_640.png")          # 640×480, 같은 구도
orange = cv2.imread("data/cctv_orange.png")            # 작업자 없이 주황 설비만
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])
GAIN = 3.0                                             # 밝기 보정 배율

# 여기에 코드를 작성하세요
def scale_polygon(vertices, base_size, width, height):                   # 기준 사진의 꼭짓점을 현재 사진에 맞춘다.
    base_width, base_height = base_size                                 # 꼭짓점을 정할 때 사용한 너비와 높이다.
    scale = (width / base_width, height / base_height)                   # 가로와 세로의 배율을 각각 구한다.
    return np.rint(np.array(vertices) * scale).astype(np.int32)          # 배율을 적용하고 정수 픽셀 좌표로 변환한다.


def vest_ratio(image, polygon):                                          # 구역 안에서 조끼 색 픽셀 수와 비율을 구한다.
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)                          # 색상 범위를 확인할 수 있도록 HSV로 변환한다.
    color_mask = cv2.inRange(hsv, LOWER, UPPER)                           # 주어진 조끼 색에 해당하는 픽셀을 흰색으로 표시한다.
    kernel = np.ones((3, 3), dtype=np.uint8)                              # 작은 색 잡음을 제거할 3×3 커널을 만든다.
    cleaned = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, kernel)         # OPEN 연산으로 작은 흰 점을 없앤다.
    zone_mask = np.zeros_like(cleaned)                                   # 같은 크기의 구역 마스크를 만든다.
    cv2.fillPoly(zone_mask, [polygon], 255)                               # 위험구역의 다각형 내부를 흰색으로 채운다.
    zone_pixels = cv2.countNonZero(zone_mask)                             # 색 비율의 분모가 될 구역 픽셀 수를 센다.
    if zone_pixels == 0:                                                 # 사진에 표시할 구역이 있는지 확인한다.
        raise ValueError("사진 안에 분석할 구역이 없습니다.")
    inside = cv2.bitwise_and(cleaned, zone_mask)                         # 색 필터와 구역 마스크에 함께 속하는 픽셀만 남긴다.
    color_pixels = cv2.countNonZero(inside)                               # 구역 안의 조끼 색 픽셀 수를 센다.
    return color_pixels, zone_pixels, color_pixels / zone_pixels * 100   # 조끼 색 픽셀, 구역 넓이, 백분율을 반환한다.


def draw_comparison(image, polygon, ratio):                               # 사진에 위험구역과 계산한 비율을 표시한다.
    view = image.copy()                                                  # 원본을 복사해 표시용 이미지를 만든다.
    cv2.polylines(view, [polygon], True, (0, 0, 255), 2)                  # 위험구역 경계선을 빨간색으로 그린다.
    label = f"Vest color: {ratio:.1f}%"                                   # 이미지에 넣을 검출 비율 문구를 만든다.
    cv2.putText(view, label, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 3, cv2.LINE_AA)  # 글자에 검은 테두리를 그린다.
    cv2.putText(view, label, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)  # 비율을 흰 글자로 쓰면 배경과 구분된다.
    return view                                                          # 구역 경계와 비율을 그린 사진을 반환한다.


if day is None or night is None or orange is None:                        # 세 입력 파일이 정상적으로 읽혔는지 확인한다.
    raise FileNotFoundError("data 폴더의 주간·야간·주황 설비 사진을 확인하세요.")

config_path = os.path.join("safety_note", "day14", "zone_config.json")    # 14일차에 저장한 구역 설정을 재사용한다.
with open(config_path, encoding="utf-8") as file:                        # 기준 해상도와 꼭짓점의 설정 파일을 연다.
    config = json.load(file)                                             # JSON에서 구역 설정을 읽는다.
polygons = config["polygons"]                                            # 이름별 구역 꼭짓점을 꺼낸다.
zone_name = "위험구역" if "위험구역" in polygons else "DANGER"              # 앞 실습에서 쓰던 두 구역 이름을 처리한다.
vertices = polygons[zone_name]                                           # 위험구역 좌표를 가져온다.

night_fixed = np.clip(night.astype(np.float32) * GAIN, 0, 255).astype(np.uint8)  # 야간 밝기를 3배로 높이고 255를 넘지 않게 한다.
photos = {"day": day, "night": night, "night_fixed": night_fixed, "orange": orange}  # 비교할 네 사진을 순서대로 모은다.
ratios = {}                                                              # 사진별 색 비율을 저장해 마지막에 비교한다.
os.makedirs(FOLDER, exist_ok=True)                                       # 결과를 저장할 폴더를 만든다.
log_path = os.path.join(FOLDER, "compare_log.csv")                        # 사진별 비율을 기록할 파일 경로를 만든다.
with open(log_path, "w", newline="", encoding="utf-8") as file:          # 결과 CSV를 쓰기 모드로 연다.
    writer = csv.writer(file)                                            # 사진별 검출 결과를 CSV로 기록한다.
    writer.writerow(["photo", "width", "height", "first_x", "first_y", "gain", "vest_pixels", "zone_pixels", "ratio_percent"])
    for name, image in photos.items():                                    # 원본과 밝기 보정 사진을 같은 방식으로 검사한다.
        height, width = image.shape[:2]                                   # 현재 사진의 높이와 너비를 가져온다.
        polygon = scale_polygon(vertices, config["base_size"], width, height)  # 현재 사진의 크기에 맞는 위험구역을 구한다.
        color_pixels, zone_pixels, ratio = vest_ratio(image, polygon)     # 위험구역에서 검출 수와 색 비율을 구한다.
        ratios[name] = ratio                                              # 화면 출력용으로 반올림하기 전의 비율을 저장한다.
        first = polygon[0].tolist()                                       # 확대된 좌표를 확인할 수 있게 첫 꼭짓점을 표시한다.
        print(f"{name} {width}x{height} 첫 꼭짓점 {first} 조끼 색 {ratio:.1f}%")
        gain = GAIN if name == "night_fixed" else 1.0                     # 밝기 보정 사진에만 3배 적용을 기록한다.
        writer.writerow([name, width, height, *first, gain, color_pixels, zone_pixels, f"{ratio:.4f}"])

        view = draw_comparison(image, polygon, ratio)                     # 위험구역과 검출 비율을 사진에 그린다.
        image_path = os.path.join(FOLDER, f"{name}_compare.png")           # 사진별 결과 이미지의 저장 경로를 만든다.
        if not cv2.imwrite(image_path, view):                              # 사진 저장에 성공했는지 확인한다.
            raise OSError(f"이미지를 저장하지 못했습니다. {image_path}")

difference = abs(ratios["night_fixed"] - ratios["day"])                    # 보정 야간과 주간의 비율 차이를 %p로 구한다.
if difference <= 0.5:                                                     # 비율 차이가 0.5%p 이내인지 확인한다.
    status = "주간과 비슷"                                                 # 주간과 비슷한 수준이라는 판정을 기록한다.
    night_note = f"주간({ratios['day']:.1f}%)과 비슷해졌습니다. 야간 화면은 밝기 보정이 필요합니다."  # 보정 후 주간과 유사한 결과를 보고한다.
else:                                                                      # 보정했어도 주간과의 차이가 큰 경우다.
    status = "확인 필요"                                                   # 영상이나 보정 설정을 다시 확인할 대상으로 표시한다.
    night_note = f"바뀌었습니다. 주간({ratios['day']:.1f}%)과 차이가 있어 야간 화면을 확인해야 합니다."
print(f"보정 결과: {status} (차이 {difference:.1f}%p)")                     # 구한 차이와 판정을 출력한다.
print("[관리자 보고]")                                                    # 이어지는 두 줄이 관리자 보고임을 표시한다.
print(f"야간은 보정 전 {ratios['night']:.1f}%에서 보정 후 {ratios['night_fixed']:.1f}%로 {night_note}")  # 보정 전후와 주간의 값을 함께 보고한다.
print(f"작업자가 없는 위험구역도 {ratios['orange']:.1f}%로 나왔습니다. "
      "주황색 설비 때문이므로 색 비율만으로 조끼 착용을 확정할 수 없습니다.")  # 같은 색의 설비도 검출되는 한계를 보고한다.
