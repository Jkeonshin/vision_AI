# . 영역 표시 도구
# 목표: 설정값을 딕셔너리로 모아 사진 3장의 구역 안 영역을 검출하고, 표시 이미지와 기록 파일을 남기는 도구를 만든다

# • 사용할 것
# 설정 딕셔너리, 함수 3개 이상
# cv2.inRange, cv2.morphologyEx, cv2.findContours
# cv2.polylines, cv2.rectangle, csv.writer, os.makedirs
# • 할 일
# @ clean_mask, find_regions, draw_result 함수로 역할 나누기
# ② 설정 파일의 다각형으로 구역 안 영역만 검출
# ③ 구역 경계선(빨강), 영역 사각형(초록), 영역 수를 그린 이미지를 저장 ® 사진, 번호, 박스, 넓이, 사용한 설정을 region_og.csv에 기록 O min_area를 600으로 바꿔 다시 검출하고 기본 설정과 비교
# • 기준을 높였을 때 생긴 문제와 설정값을 남겨야 하는 이유를 운영 메모로 출력


# #- 출력 예 -
# day 기준 100 * 1개 [((190, 160, 16, 35), 510.0)] / 기준 600+ 0개
# noise 기준 100 * 1개 [((190, 160, 16, 35), 510.0)] / 기준 600- 0개 orange 기준 100- 1개 [((245, 165, 40, 20), 741.0)] / 기준 680- 1개
# ME: ['day_regions. png', 'noise_regions.png', 'orange_regions.png', 'region_log.csv', 'threshold_log.csv']
# [운영 메모] 기준을 600으로 높이면 작업자는 놓치고 설비 덮개만 남는다. 결과와 설정값을 함께 남겨야 왜 잡혔는지, 왜 놓쳤는 지 설명할 수 있다.

import os
import csv
import json
import numpy as np
import cv2

FOLDER = os.path.join("safety_note", "day15")
photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
SETTINGS = {"lower": [5, 120, 120], "upper": [20, 255, 255],   # 조끼 색 범위 (H, S, V)
            "open": 3, "close": 5, "min_area": 100}

# 여기에 코드를 작성하세요
def clean_mask(img, settings):                                          # 설정에 따라 조끼 색 마스크를 만들고 정리한다.
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                            # 원본 사진을 HSV 색 공간으로 바꾼다.
    lower = np.array(settings["lower"], dtype=np.uint8)                   # 조끼 색 범위의 하한을 가져온다.
    upper = np.array(settings["upper"], dtype=np.uint8)                   # 조끼 색 범위의 상한을 가져온다.
    mask = cv2.inRange(hsv, lower, upper)                                 # 설정한 색 범위 안의 픽셀만 흰색으로 표시한다.
    for name, operation in (("open", cv2.MORPH_OPEN), ("close", cv2.MORPH_CLOSE)):
        size = settings[name]                                            # 현재 연산의 커널 크기를 가져온다.
        kernel = np.ones((size, size), dtype=np.uint8)                    # 해당 크기의 정사각형 커널을 만든다.
        mask = cv2.morphologyEx(mask, operation, kernel)                  # OPEN으로 점을 제거하고 CLOSE로 구멍을 메운다.
    return mask                                                          # 정리한 마스크를 반환한다.


def find_regions(mask, polygon, min_area):                               # 위험구역 안에서 넓이 조건을 만족하는 영역을 찾는다.
    zone_mask = np.zeros_like(mask)                                      # 구역을 표시할 검은 마스크를 만든다.
    cv2.fillPoly(zone_mask, [polygon], 255)                               # 설정 파일에서 읽은 다각형 안을 흰색으로 채운다.
    inside = cv2.bitwise_and(mask, zone_mask)                            # 위험구역 안에 있는 부분만 남긴다.
    contours, _ = cv2.findContours(inside, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 구역 안에서 바깥 윤곽선을 찾는다.
    regions = []                                                         # 조건을 통과한 박스와 넓이를 모은다.
    for contour in contours:                                             # 윤곽선을 하나씩 확인한다.
        area = cv2.contourArea(contour)                                    # 윤곽선이 둘러싼 넓이를 계산한다.
        if area >= min_area:                                              # 넓이가 설정의 최솟값 이상인지 확인한다.
            regions.append((cv2.boundingRect(contour), area))              # 영역을 둘러싼 박스와 넓이를 저장한다.
    return regions                                                        # 조건을 통과한 영역 목록을 반환한다.


def draw_result(img, polygon, regions):                                   # 위험구역과 검출 영역을 사진에 표시한다.
    view = img.copy()                                                     # 원본 이미지의 사본을 만든다.
    cv2.polylines(view, [polygon], True, (0, 0, 255), 2)                   # 위험구역 경계선을 빨간색으로 그린다.
    for (x, y, width, height), _ in regions:                               # 검출된 영역의 사각형 좌표를 꺼낸다.
        cv2.rectangle(view, (x, y), (x + width - 1, y + height - 1), (0, 255, 0), 2)  # 검출 영역을 초록 사각형으로 표시한다.
    label = f"Regions: {len(regions)}"                                     # 이미지 위에 표시할 영역 수 문구를 만든다.
    cv2.putText(view, label, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 3, cv2.LINE_AA)  # 문구가 잘 보이도록 바깥선을 그린다.
    cv2.putText(view, label, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)  # 영역 수를 흰 글자로 쓴다.
    return view                                                           # 표시가 끝난 이미지를 반환한다.


def write_regions(writer, photo, regions, settings):                     # 사진별 영역과 사용한 설정을 CSV에 기록한다.
    settings_text = json.dumps(settings, ensure_ascii=False)              # 사용한 설정을 JSON 문자열로 담는다.
    if not regions:                                                       # 검출된 영역이 0개인 경우도 기록한다.
        writer.writerow([photo, settings["min_area"], 0, "", "", "", "", "", "", settings_text])
        return                                                            # 기록할 박스가 없으므로 여기서 끝낸다.
    for number, (box, area) in enumerate(regions, start=1):                # 각 검출 영역에 행 번호를 부여한다.
        writer.writerow([photo, settings["min_area"], len(regions), number, *box, f"{area:.1f}", settings_text])  # 박스와 넓이, 설정을 한 행에 쓴다.


config_path = os.path.join("safety_note", "day14", "zone_config.json")    # 14일차에 저장한 구역 설정을 재사용한다.
with open(config_path, encoding="utf-8") as file:                        # 위험구역의 좌표가 저장된 파일을 연다.
    polygons = json.load(file)["polygons"]                                # 이름별 다각형 꼭짓점을 불러온다.
zone_name = "위험구역" if "위험구역" in polygons else "DANGER"              # 이전 실습에서 쓰던 두 구역 이름을 처리한다.
polygon = np.array(polygons[zone_name], dtype=np.int32)                   # 위험구역 꼭짓점을 정수 배열로 바꾼다.

os.makedirs(FOLDER, exist_ok=True)                                        # 결과를 저장할 폴더를 만든다.
strict_settings = dict(SETTINGS, min_area=600)                             # 기본 설정을 복사해 면적 기준만 600으로 바꾼다.
log_path = os.path.join(FOLDER, "region_log.csv")                          # 영역 기록 파일의 경로를 만든다.
saved = ["region_log.csv"]                                                 # 이번 실습에서 생성한 파일을 기록한다.
with open(log_path, "w", newline="", encoding="utf-8") as file:           # CSV 파일을 열고 결과를 기록한다.
    writer = csv.writer(file)                                             # CSV의 각 행을 쓰는 도구를 만든다.
    writer.writerow(["photo", "min_area", "count", "number", "x", "y", "width", "height", "area", "settings"])
    for name, filename in photos.items():                                 # 주간, 잡음, 설비 덮개 사진을 순서대로 분석한다.
        img = cv2.imread(filename)                                       # 주어진 경로에서 사진을 읽는다.
        if img is None:                                                   # 사진을 읽지 못했는지 확인한다.
            raise FileNotFoundError(f"사진을 읽지 못했습니다. {filename}")   # 읽지 못한 파일의 경로를 알린다.

        mask = clean_mask(img, SETTINGS)                                  # 두 기준에서 공통으로 사용할 색 마스크를 만든다.
        basic = find_regions(mask, polygon, SETTINGS["min_area"])          # 기본 면적 기준 100으로 영역을 검출한다.
        strict = find_regions(mask, polygon, strict_settings["min_area"])  # 면적 기준을 600으로 올려 다시 검출한다.
        print(f"{name} 기준 {SETTINGS['min_area']}: {len(basic)}개 {basic} / 기준 {strict_settings['min_area']}: {len(strict)}개")
        write_regions(writer, name, basic, SETTINGS)                      # 기본 기준 결과와 설정을 CSV에 기록한다.
        write_regions(writer, name, strict, strict_settings)              # 높인 기준에서 검출이 0개인 경우까지 기록한다.

        filename_out = f"{name}_regions.png"                               # 사진마다 기본 기준의 결과 파일명을 정한다.
        view = draw_result(img, polygon, basic)                           # 기본 검출 결과를 사진에 그린다.
        if not cv2.imwrite(os.path.join(FOLDER, filename_out), view):     # 표시 결과를 저장한다.
            raise OSError(f"이미지를 저장하지 못했습니다. {filename_out}")
        saved.append(filename_out)                                        # 저장이 끝난 이미지 이름을 목록에 추가한다.

if os.path.isfile(os.path.join(FOLDER, "threshold_log.csv")):               # 앞 실습의 임계값 CSV가 있으면 폴더 목록에 포함한다.
    saved.append("threshold_log.csv")                                      # 기존 CSV를 다시 작성하지 않고 이름만 추가한다.
print(f"저장 폴더: {sorted(saved)}")                                        # 결과 폴더에서 확인할 파일들을 안내한다.
print("[운영 메모] 기준을 600으로 높이면 작업자는 놓치고 설비 덮개만 남는다. "
      "결과와 설정값을 함께 남겨야 왜 잡혔는지, 왜 놓쳤는지 설명할 수 있다.")  # 기준 변경으로 생긴 문제와 기록 이유를 설명한다.
