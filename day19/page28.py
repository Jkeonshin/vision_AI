# 슬라이드 27. 종합 실습 - ① 사진 처리 함수 모음 (학생용)
#
# ■ 문제  화면 코드 없이 사진만 다루는 함수를 한 파일에 모으고, 다른 파일에서 불러 쓸 수 있게 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - cv2.imread, cvtColor, rectangle, np.clip
#   - json.load, 딕셔너리, 함수, None
#   - if __name__ == '__main__'
#
# ■ 할 일
#   ① read_photo(path) : RGB 사진 반환, 파일이 없으면 None
#   ② adjust(image, brightness, contrast) : 대비를 곱하고 밝기를 더한 뒤 0~255로 자르기
#   ③ load_zones(path) : 구역 좌표와 기준 크기 읽기
#   ④ fit_zone(box, base, image) : 사진 크기에 맞게 좌표 늘리거나 줄이기
#   ⑤ draw_zone(image, box) : 복사본에 구역을 그린 사진과 잘라 낸 사진 반환
#   ⑥ 시험 코드는 파일을 직접 실행할 때만 동작하게 하기
#
# ■ 출력 예
#   data/cctv_night.png → 구역 (180, 130, 310, 225) 크기 130 x 95
#     밝기 45 → 110 / 원본 그대로: True
#   data/cctv_night_640.png → 구역 (360, 260, 620, 450) 크기 260 x 190
#     밝기 45 → 110 / 원본 그대로: True
#   data/none.png → 사진이 없습니다
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • cv2.imread는 파일이 없으면 None을 준다
#   • 늘어난 배수 : 사진 가로 / 기준 가로
#   • 선 두께도 사진 크기에 맞춘다 : max(2, 가로 // 160)
#   • 화면 파일에서는 from photo_tools import adjust
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import cv2
import numpy as np

# 주어진 데이터 (구역 설정 파일과 시험할 사진)
CONFIG = "data/zone_config.json"
PHOTOS = ["data/cctv_night.png", "data/cctv_night_640.png", "data/none.png"]

# 여기에 코드를 작성하세요

def read_photo(path):                                      # 사진 파일을 RGB 배열로 읽는 함수
    image = cv2.imread(path)                               # OpenCV로 사진을 읽음
    if image is None:                                      # 파일이 없거나 읽기에 실패했는지 확인
        return None                                        # 읽지 못한 경우 None을 반환
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)           # OpenCV의 BGR을 화면용 RGB로 변환
    


def adjust(image, brightness, contrast):                  # 사진의 밝기와 대비를 조절하는 함수
    if image is None:                                      # 사진이 없는지 확인
        return None                                        # 사진이 없으면 결과도 None으로 반환
    changed = image.astype(np.float32) * contrast          # 오버플로를 막기 위해 실수형으로 바꾸고 대비를 곱함
    changed = changed + brightness                         # 모든 픽셀에 밝기 값을 더함
    return np.clip(changed, 0, 255).astype(np.uint8)       # 픽셀 범위를 제한하고 이미지 자료형으로 변환


def load_zones(path):                                      # 구역 설정 파일을 읽는 함수
    with open(path, encoding="utf-8") as file:             # 설정 파일을 UTF-8 문자로 열기
        config = json.load(file)                            # JSON 내용을 딕셔너리로 읽음
    return config["zones"], config["base_size"]           # 구역 좌표와 기준 사진 크기를 반환

#[180, 130, 310, 225], [320, 240] , 이미지
def fit_zone(box, base, image):                             # 사진 크기에 맞춰 구역 좌표를 변환하는 함수
    height, width = image.shape[:2]                         # 현재 사진의 세로와 가로 크기를 확인
    scale_x = width / base[0]                               # 기준 가로에 대한 현재 사진의 배수를 계산
    scale_y = height / base[1]                              # 기준 세로에 대한 현재 사진의 배수를 계산
    x1, y1, x2, y2 = box                                    # 기준 사진의 네 좌표를 꺼냄
    return (                                                 # 현재 사진에 맞춘 네 좌표를 반환
        round(x1 * scale_x),                                  # 왼쪽 x 좌표를 가로 배수로 변환
        round(y1 * scale_y),                                  # 위쪽 y 좌표를 세로 배수로 변환
        round(x2 * scale_x),                                  # 오른쪽 x 좌표를 가로 배수로 변환
        round(y2 * scale_y),                                  # 아래쪽 y 좌표를 세로 배수로 변환
    )                                                        # 좌표 변환을 끝냄


def draw_zone(image, box):                                  # 구역 테두리와 잘라낸 사진을 만드는 함수
    if image is None:                                        # 사진이 없는지 확인
        return None, None                                    # 사진이 없으면 두 결과를 비움
    x1, y1, x2, y2 = box                                     # 구역의 네 좌표를 꺼냄
    result = image.copy()                                    # 원본 사진이 바뀌지 않도록 복사
    thickness = max(2, image.shape[1] // 160)                # 사진 크기에 맞춰 테두리 두께를 계산
    cv2.rectangle(result, (x1, y1), (x2, y2), (255, 0, 0), thickness)  # 복사본에 파란색 구역 테두리를 그림
    cropped = image[y1:y2, x1:x2]                            # 원본 사진에서 y와 x 순서로 구역을 잘라 냄
    return result, cropped                                   # 테두리 사진과 잘라낸 사진을 반환


if __name__ == "__main__":                                 # 파일을 직접 실행했을 때만 시험 코드를 실행
    zones, base = load_zones(CONFIG)                         # 구역 설정과 기준 사진 크기를 읽음
    print(zones)
    print(base)

    danger_box = zones["위험구역"]                            # 시험에 사용할 위험구역 좌표를 선택
    for path in PHOTOS:                                      # 주간 사진, 큰 사진, 없는 사진을 차례로 시험
        image = read_photo(path)                             # 시험할 사진을 읽음
        if image is None:                                    # 사진을 읽지 못했는지 확인
            print(f"{path} → 사진이 없습니다")                # 없는 사진의 결과를 출력
            continue                                         # 다음 시험으로 넘어감
        fitted_box = fit_zone(danger_box, base, image)       # 현재 사진 크기에 맞는 구역 좌표를 계산
        marked, cropped = draw_zone(image, fitted_box)       # 구역을 표시하고 구역 사진을 잘라 냄
        adjusted = adjust(image, 65, 1.0)                   # 밝기를 65만큼 높여 보정 사진을 만듦
        original_same = np.array_equal(image, read_photo(path))  # 처리 뒤 원본 사진이 같은지 확인
        width = fitted_box[2] - fitted_box[0]                # 구역의 가로 크기를 계산
        height = fitted_box[3] - fitted_box[1]               # 구역의 세로 크기를 계산
        print(f"{path} → 구역 {fitted_box} 크기 {width} x {height}")  # 좌표와 구역 크기를 출력
        print(f"  밝기 {image.mean():.0f} → {adjusted.mean():.0f} / 원본 그대로: {original_same}")  # 밝기와 원본 보존 결과를 출력
