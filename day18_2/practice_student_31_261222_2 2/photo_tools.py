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
