BASE = (320, 240)  # 꼭짓점을 정한 화면 크기
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]

# # ── 출력 예 ──
# day320 320×240 V120 4.5% / V40 4.5% 차이 없음
# day640 640×480 V120 4.6% / V40 4.6% 차이 없음
# night480 480×360 V120 0.0% / V40 4.6% 밝기 영향
# 정리: 크기가 다르면 픽셀 수도 달라지므로 구역 넓이로 나눈 비율로 비교한다.

import csv                                                              # 검출 결과를 CSV로 기록한다.
import json                                                             # 꼭짓점 설정을 저장하고 다시 읽는다.
import os                                                               # 결과 폴더를 만든다.
from pathlib import Path                                                # 실행 파일을 기준으로 경로를 찾는다.
import cv2                                                              # 이미지 처리에 사용한다.
import numpy as np                                                       # 꼭짓점 좌표와 마스크를 배열로 만든다.


def save_zone_config(config_path, vertices):                             # 구역 설정을 JSON 파일에 저장한다.
    if len(vertices) < 3:                                                # 꼭짓점이 3개 미만이면 저장하지 않는다.
        return False                                                     # 파일을 만들거나 기존 설정을 덮어쓰지 않는다.
    os.makedirs(config_path.parent, exist_ok=True)                      # 설정을 저장할 폴더를 만든다.
    config = {"base_size": BASE, "polygons": {"DANGER": vertices}}        # 기준 크기와 이름별 꼭짓점을 담는다.
    with config_path.open("w", encoding="utf-8") as file:                # 설정 파일을 쓰기 모드로 연다.
        json.dump(config, file, ensure_ascii=False, indent=2)            # 구역 설정을 JSON 형식으로 쓴다.
    return True                                                          # 설정 저장 성공을 반환한다.


def make_zone_mask(vertices, base_size, image_size):                     # 사진 크기에 맞춰 구역 마스크를 만든다.
    width, height = image_size                                           # 현재 사진의 너비와 높이를 꺼낸다.
    base_width, base_height = base_size                                 # 기준 화면의 너비와 높이를 꺼낸다.
    scale = (width / base_width, height / base_height)                   # 가로와 세로의 배율을 각각 구한다.
    polygon = np.rint(np.array(vertices) * scale).astype(np.int32)        # 꼭짓점에 배율을 곱하고 픽셀 좌표로 반올림한다.
    mask = np.zeros((height, width), dtype=np.uint8)                     # 사진과 같은 크기의 검은 마스크를 만든다.
    cv2.fillPoly(mask, [polygon], 255)                                   # 다각형 안쪽을 흰색으로 채운다.
    return polygon, mask                                                 # 경계선용 좌표와 계산용 마스크를 반환한다.


def tile(image, title):  # 서로 다른 해상도를 보기 편하게 같은 크기로 표시한다.
    frame = cv2.resize(image, (320, 240), interpolation=cv2.INTER_AREA)  # 측정 후 표시용 사진만 줄인다.
    bar = np.full((36, 320, 3), (56, 37, 20), dtype=np.uint8)  # 제목 배경을 만든다.
    cv2.putText(bar, title, (12, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (255, 255, 255), 1, cv2.LINE_AA)  # 측정값을 적는다.
    return np.vstack([bar, frame])  # 제목과 결과 화면을 합친다.


def main():                                                              # 설정, 검출, 결과 저장을 차례로 실행한다.
    workspace = Path(__file__).resolve().parents[2]                       # workspace 경로를 찾는다.
    output_dir = Path(__file__).resolve().parent / "data/safety_note"                     # 결과를 모을 폴더를 정한다.
    config_path = output_dir / "zone_config.json"                        # 구역 설정 파일 경로를 정한다.
    if not save_zone_config(config_path, points):                        # 꼭짓점이 부족하면 분석을 종료한다.
        print("꼭짓점이 3개 이상이어야 구역을 저장할 수 있습니다.")
        return

    with config_path.open(encoding="utf-8") as file:                      # 방금 저장한 JSON을 다시 연다.
        config = json.load(file)                                         # 저장된 기준 크기와 꼭짓점을 읽는다.

    day = cv2.imread(str(workspace / "data" / "cctv_day.png"))             # 주간 원본 사진을 읽는다.
    night = cv2.imread(str(workspace / "data" / "cctv_night.png"))         # 야간 원본 사진을 읽는다.
    if day is None or night is None:                                     # 사진을 읽지 못했는지 확인한다.
        raise FileNotFoundError("data 폴더의 주간·야간 사진을 읽을 수 없습니다.")
    photos = {
        "day320": day,                                                   # 주간 원본은 그대로 사용한다.
        "day640": cv2.resize(day, (640, 480)),                            # 같은 주간 사진을 640×480으로 확대한다.
        "night480": cv2.resize(night, (480, 360)),                        # 야간 사진을 480×360으로 맞춘다.
    }

    panels = []  # 해상도별 비교 화면을 모은다.
    upper = np.array([20, 255, 255], dtype=np.uint8)                      # 조끼 색의 HSV 상한을 정한다.
    zone_color = (0, 0, 255)                                             # BGR 빨간색으로 구역을 표시한다.
    with (output_dir / "color_log.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)                                       # 기록할 행을 CSV 형식으로 바꾼다.
        writer.writerow(["photo", "zone", "v_min", "vest_pixels", "ratio_percent"])  # 열 제목을 쓴다.
        for photo_name, image in photos.items():                         # 출력 예의 세 이미지를 순서대로 확인한다.
            height, width = image.shape[:2]                             # 현재 사진 크기를 가져온다.
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)                  # 색과 밝기를 비교할 수 있도록 HSV로 바꾼다.
            for zone, vertices in config["polygons"].items():            # JSON에서 읽은 구역을 적용한다.
                polygon, zone_mask = make_zone_mask(vertices, config["base_size"], (width, height))
                area = cv2.countNonZero(zone_mask)                       # 구역 안 픽셀 수를 분모로 사용한다.
                if area == 0:  # 구역이 화면 밖이면 0으로 나누지 않는다.
                    raise ValueError(f"{photo_name} {zone} 구역이 비어 있습니다.")
                tiles = []  # 밝기별 검출 화면을 저장한다.
                ratios = {}                                              # 밝기 기준별 비율을 저장한다.
                for v_min in (120, 40):                                  # 밝기 하한 두 가지를 같은 사진에서 비교한다.
                    lower = np.array([5, 150, v_min], dtype=np.uint8)      # 색상과 채도를 고정하고 밝기 하한만 바꾼다.
                    color_mask = cv2.inRange(hsv, lower, upper)           # 조끼 색 범위에 해당하는 픽셀을 찾는다.
                    inside = cv2.bitwise_and(zone_mask, color_mask)      # 조끼 색 중 구역 안쪽만 남긴다.
                    count = cv2.countNonZero(inside)                     # 구역 안에서 검출된 픽셀을 센다.
                    ratios[v_min] = count / area * 100                   # 픽셀 수를 구역 넓이로 나눠 백분율을 구한다.
                    only = cv2.bitwise_and(image, image, mask=inside)  # 구역 안에서 찾은 색만 남긴다.
                    target = output_dir / f"{photo_name}_{zone}_color_v{v_min}.png"  # 기준별로 이름을 나눈다.
                    if not cv2.imwrite(str(target), only):  # 결과 저장을 확인한다.
                        raise OSError(target)  # 저장에 실패한 파일을 알려 준다.
                    tiles.append(tile(only, f"V{v_min}   {count} / {area}   {ratios[v_min]:.1f}%"))  # 분자와 분모를 함께 표시한다.
                    writer.writerow([photo_name, zone, v_min, count, f"{ratios[v_min]:.4f}"])

                text = f"V120 {ratios[120]:.1f}% / V40 {ratios[40]:.1f}%"   # 두 비율을 표시할 문장을 만든다.
                comparison = "차이 없음" if ratios[120] == ratios[40] else "밝기 영향"
                print(f"{photo_name} {width}×{height} {text} {comparison}")

                overlay = image.copy()                                   # 구역 색을 칠할 사본을 만든다.
                cv2.fillPoly(overlay, [polygon], zone_color)              # 분석한 구역을 빨간색으로 채운다.
                view = cv2.addWeighted(image, 0.65, overlay, 0.35, 0)      # 원본과 섞어 반투명 구역을 만든다.
                cv2.polylines(view, [polygon], True, zone_color, 2)       # 다각형 경계선을 그린다.
                cv2.putText(view, text, (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 3, cv2.LINE_AA)
                cv2.putText(view, text, (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
                image_path = output_dir / f"{photo_name}_{zone}_zone.png"  # 구역 안내도 경로를 만든다.
                if not cv2.imwrite(str(image_path), view):  # 안내도를 저장한다.
                    raise OSError(image_path)  # 실패한 파일을 알린다.
                panels.append(np.hstack([tile(view, f"{photo_name}   {width} x {height}"), *tiles]))  # 세 화면을 좌우로 붙인다.
    if not cv2.imwrite(str(output_dir / "comparison.png"), np.vstack(panels)):  # 세 해상도를 위아래로 붙인다.
        raise OSError(output_dir)  # 비교 그림 저장 실패를 알린다.

    print("정리: 크기가 다르면 픽셀 수도 달라지므로 구역 넓이로 나눈 비율로 비교한다.")
    print("운영 메모: 같은 밝기 기준이라도 야간에는 조끼 색 검출이 줄어들 수 있다. "
          "검출 비율만으로 착용 여부를 판단하지 말고 원본 화면과 조명을 함께 확인한다.")


if __name__ == "__main__":                                               # 이 파일을 실행했을 때 분석을 시작한다.
    main()                                                               # 주어진 사진으로 실습을 실행한다.
