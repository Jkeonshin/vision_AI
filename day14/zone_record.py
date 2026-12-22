import csv                                                              # 검출 결과를 CSV 파일로 기록한다.
import json                                                             # 꼭짓점 설정을 저장하고 다시 읽는다.
import os                                                               # 결과를 저장할 폴더를 만든다.
from pathlib import Path                                                # 실행 파일을 기준으로 경로를 찾는다.

import cv2                                                              # 이미지 읽기와 그리기에 사용한다.
import numpy as np                                                       # 꼭짓점, 마스크, HSV 범위를 배열로 만든다.

WORKSPACE = Path(__file__).resolve().parents[2]                           # workspace 폴더를 찾는다.
FOLDER = Path(__file__).resolve().parent / "data/safety_note" / "exam_9"                             # 앞 실습과 결과를 분리한다.
USE_MOUSE = False                                                        # True로 바꾸면 마우스로 꼭짓점을 선택한다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]       # 기본 위험구역의 꼭짓점 좌표다.
photos = {"day": "data/cctv_day.png", "orange": "data/cctv_orange.png"}     # 분석할 두 사진의 경로다.
LOWER = np.array([5, 120, 120], dtype=np.uint8)                            # 조끼 색으로 인정할 HSV 하한이다.
UPPER = np.array([20, 255, 255], dtype=np.uint8)                           # 조끼 색으로 인정할 HSV 상한이다.
ZONE_COLOR = (0, 0, 255)                                                  # 위험구역을 빨간색으로 표시한다.


def pick_points(image):                                                  # 마우스로 좌표를 선택할 때 실행한다.
    vertices = []                                                        # 클릭한 꼭짓점을 순서대로 모은다.
    preview = image.copy()                                               # 선택한 점을 표시할 사본을 만든다.
    window = "Click vertices, Enter to finish, Esc to cancel"            # 입력 방법을 창 제목에 표시한다.

    def on_mouse(event, x, y, _flags, _param):                            # 마우스 이벤트에서 클릭 좌표를 받는다.
        if event == cv2.EVENT_LBUTTONDOWN:                               # 왼쪽 버튼을 누를 때만 기록한다.
            vertices.append([x, y])                                      # 클릭 좌표를 꼭짓점으로 추가한다.
            cv2.circle(preview, (x, y), 4, ZONE_COLOR, -1)                 # 선택한 위치에 점을 그린다.
            cv2.imshow(window, preview)                                  # 창에 선택 결과를 바로 보여준다.

    cv2.imshow(window, preview)                                          # 입력할 주간 사진을 표시한다.
    cv2.setMouseCallback(window, on_mouse)                               # 창에 마우스 콜백을 연결한다.
    try:                                                                 # 선택이 끝나면 창을 정리한다.
        while cv2.getWindowProperty(window, cv2.WND_PROP_VISIBLE) >= 1:   # 입력 창이 열려 있는 동안 키를 받는다.
            key = cv2.waitKey(30) & 0xFF                                  # 입력된 키를 확인한다.
            if key in (10, 13):                                          # Enter를 누르면 현재 꼭짓점을 확정한다.
                return vertices
            if key == 27:                                                # Esc를 누르면 입력을 취소한다.
                break
    finally:
        cv2.destroyAllWindows()                                          # 마우스 입력 창을 닫는다.
    return []                                                            # 취소하면 꼭짓점이 없는 것으로 처리한다.


def save_zone_config(path, vertices, image):                             # 기준 크기와 구역 좌표를 저장한다.
    if len(vertices) < 3:                                                # 세 점 미만으로는 다각형을 만들 수 없다.
        return False                                                     # 설정 파일을 쓰기 전에 종료한다.
    os.makedirs(path.parent, exist_ok=True)                              # 파일을 저장할 폴더를 만든다.
    height, width = image.shape[:2]                                      # 꼭짓점의 기준 사진 크기를 구한다.
    config = {"base_size": [width, height], "polygons": {"위험구역": vertices}}
    with path.open("w", encoding="utf-8") as file:                       # 설정 파일을 쓰기 모드로 연다.
        json.dump(config, file, ensure_ascii=False, indent=2)            # 한글 구역 이름을 그대로 저장한다.
    return True                                                          # 설정 파일 저장이 끝났음을 알린다.


def analyze_photo(image, vertices):                                     # 사진 한 장에서 구역을 표시하고 조끼 색을 찾는다.
    polygon = np.array(vertices, dtype=np.int32)                        # JSON 좌표를 OpenCV용 정수 배열로 바꾼다.
    zone_mask = np.zeros(image.shape[:2], dtype=np.uint8)                # 사진 크기에 맞는 검은 구역 마스크를 만든다.
    cv2.fillPoly(zone_mask, [polygon], 255)                               # 구역 안쪽만 흰색으로 채운다.
    area = cv2.countNonZero(zone_mask)                                   # 구역 안 픽셀을 세어 넓이를 구한다.
    if area == 0:                                                        # 사진 안에 분석할 구역이 있는지 확인한다.
        raise ValueError("사진 안에 분석할 구역이 없습니다.")

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)                         # 사진을 HSV로 바꾼다.
    color_mask = cv2.inRange(hsv, LOWER, UPPER)                           # 조끼 색 범위에 드는 픽셀을 찾는다.
    inside = cv2.bitwise_and(zone_mask, color_mask)                      # 구역 안에 있는 조끼 색 픽셀만 선택한다.
    count = cv2.countNonZero(inside)                                     # 조건을 만족한 픽셀의 개수를 센다.
    ratio = count / area * 100                                          # 구역 넓이로 나누어 백분율을 계산한다.
    color_view = cv2.bitwise_and(image, image, mask=inside)              # 선택한 픽셀의 원래 색만 남긴다.

    overlay = image.copy()                                               # 구역을 칠할 사본을 만든다.
    cv2.fillPoly(overlay, [polygon], ZONE_COLOR)                          # 사본의 구역 안쪽을 빨간색으로 채운다.
    zone_view = cv2.addWeighted(image, 0.65, overlay, 0.35, 0)            # 원본과 섞어 반투명 구역을 만든다.
    cv2.polylines(zone_view, [polygon], True, ZONE_COLOR, 2)              # 구역 둘레에 경계선을 그린다.
    label = f"Vest color: {ratio:.1f}%"                                  # 안내 이미지에 쓸 비율 문구를 만든다.
    cv2.putText(zone_view, label, (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(zone_view, label, (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    return count, ratio, zone_view, color_view                          # 계산 결과와 저장할 이미지 두 장을 돌려준다.


def main():                                                              # 설정 저장부터 사진별 분석까지 실행한다.
    images = {}                                                          # 읽은 사진을 이름별로 보관한다.
    for name, filename in photos.items():                                # 주간 사진과 설비 덮개 사진을 읽는다.
        image = cv2.imread(str(WORKSPACE / filename))                    # 실행 위치와 상관없이 원본 파일을 찾는다.
        if image is None:                                                # 사진 읽기에 실패했는지 확인한다.
            raise FileNotFoundError(f"이미지를 읽을 수 없습니다. {filename}")
        images[name] = image                                             # 검출에 쓸 사진으로 보관한다.

    vertices = pick_points(images["day"]) if USE_MOUSE else points       # 입력 모드에 맞춰 꼭짓점을 가져온다.
    config_path = FOLDER / "zone_config.json"                            # JSON을 저장할 경로를 정한다.
    if not save_zone_config(config_path, vertices, images["day"]):       # 꼭짓점이 부족하면 사진 분석도 종료한다.
        print("꼭짓점이 3개 미만이라 구역 설정을 저장하지 않았습니다.")
        return
    with config_path.open(encoding="utf-8") as file:                      # 저장한 JSON을 다시 연다.
        config = json.load(file)                                         # 설정의 꼭짓점을 불러온다.

    csv_path = FOLDER / "color_log.csv"                                   # 사진별 분석 결과를 기록할 경로다.
    saved = [config_path.name, csv_path.name]                            # 이번 실행에서 저장한 파일 이름을 모은다.
    with csv_path.open("w", encoding="utf-8", newline="") as file:       # CSV 파일을 쓰기 모드로 연다.
        writer = csv.writer(file)                                       # 결과를 CSV 한 줄씩 기록한다.
        writer.writerow(["photo", "zone", "vest_pixels", "ratio_percent"])  # 사진, 구역, 검출 픽셀, 비율을 기록한다.
        for name, image in images.items():                               # 두 사진을 차례로 분석한다.
            for zone, vertices in config["polygons"].items():            # 읽어 온 JSON의 구역 좌표를 사용한다.
                count, ratio, zone_view, color_view = analyze_photo(image, vertices)
                print(f"{name} {zone} 조끼 색 {count}픽셀 {ratio:.1f}%")    # 문제의 출력 형식에 맞춰 결과를 보여준다.
                writer.writerow([name, zone, count, f"{ratio:.1f}"])      # 사진별 검출값을 CSV에 한 줄씩 기록한다.
                for suffix, result in (("zone", zone_view), ("color", color_view)):
                    filename = f"{name}_{suffix}.png"                    # 사진별로 구역 표시와 색 추출 파일 이름을 정한다.
                    if not cv2.imwrite(str(FOLDER / filename), result):  # 이미지가 저장되었는지 확인한다.
                        raise OSError(f"이미지를 저장할 수 없습니다. {filename}")
                    saved.append(filename)                               # 저장한 이미지 이름을 추가한다.

    rows = []  # 원본, 구역, 색 추출 결과를 한 장에 모은다.
    for name, image in images.items():  # 각 사진을 한 행으로 배치한다.
        panels = []  # 이 행에 들어갈 그림을 모은다.
        for tag in ("source", "zone", "color"):  # 왼쪽부터 원본, 구역, 검출 결과 순이다.
            frame = image if tag == "source" else cv2.imread(str(FOLDER / f"{name}_{tag}.png"))  # 결과를 다시 읽는다.
            bar = np.full((32, frame.shape[1], 3), (58, 38, 21), np.uint8)  # 제목 배경을 만든다.
            cv2.putText(bar, f"{name}  /  {tag}", (12, 22), cv2.FONT_HERSHEY_SIMPLEX, .55, (255,255,255), 1, cv2.LINE_AA)  # 비교 항목을 적는다.
            panels.append(np.vstack([bar, frame]))  # 사진 위에 제목을 붙인다.
        rows.append(np.hstack(panels))  # 세 장을 옆으로 붙인다.
    if not cv2.imwrite(str(FOLDER.parent / "exam_9_comparison.png"), np.vstack(rows)):  # 과제 파일 6개와 비교 그림을 분리한다.
        raise OSError(FOLDER.parent)  # 저장에 실패하면 경로를 알린다.
    print(f"저장: {sorted(saved)}")                                       # 이번 실습에서 저장한 파일을 보여준다.
    if USE_MOUSE:  # 직접 선택한 구역에는 기본 예시의 결론을 적용하지 않는다.
        print("[운영 메모] 색 비율은 장면 선별에만 사용하고 원본에서 사람과 물체를 구분하세요.")  # 임의 구역의 확인 사항이다.
        return  # 기본 구역에 해당하는 설명은 건너뛴다.
    print("[운영 메모] orange 사진의 구역에는 작업자가 없는데 설비 덮개 때문에 비율이 더 높다. "
          "색 비율만으로 조끼 착용이나 침범 여부를 판단할 수 없으므로 확인할 장면을 고르는 데 참고한다.")


if __name__ == "__main__":                                               # 이 파일을 직접 실행했을 때만 분석을 시작한다.
    main()                                                               # 실습을 실행한다.
