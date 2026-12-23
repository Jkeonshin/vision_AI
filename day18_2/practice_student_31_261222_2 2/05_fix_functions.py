# 슬라이드 26. 실습 - 잘못된 함수 네 개 고치기 (학생용)
#
# ■ 문제  화면은 뜨지만 결과가 틀리는 함수 네 개의 원인을 찾아 고치고, 고치기 전과 후를 같은 시험으로 비교한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - astype, np.clip, copy, 배열 자르기
#   - np.array_equal, shape, is None
#   - 함수, 딕셔너리, if문
#
# ■ 할 일
#   ① bright_bad : 밝게 했는데 밝은 곳이 어두워지는 이유를 찾아 bright_good 만들기
#   ② draw_bad : 원본 사진까지 바뀌는 이유를 찾아 draw_good 만들기
#   ③ crop_bad : 가로와 세로가 바뀐 이유를 찾아 crop_good 만들기
#   ④ empty_bad : 출력이 두 개인 화면에서 사진이 없을 때 실패하는 이유를 찾아 empty_good 만들기
#   ⑤ 시험 네 개를 만들어 고치기 전과 후의 결과를 '틀림 / 맞음'으로 출력
#
# ■ 출력 예
#   밝기: 고치기 전 틀림 → 고친 뒤 맞음
#   그리기: 고치기 전 틀림 → 고친 뒤 맞음
#   자르기: 고치기 전 틀림 → 고친 뒤 맞음
#   빈 입력: 고치기 전 틀림 → 고친 뒤 맞음
#   200 + 100 = 44 (고치기 전) / 255 (고친 뒤)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np

# 주어진 데이터 (잘못된 함수 네 개)
def bright_bad(image, value):                          # 밝기 더하기
    return image + np.uint8(value)

def draw_bad(image):                                   # 구역 그리기
    cv2.rectangle(image, (2, 2), (6, 4), (255, 0, 0), 1)
    return image

def crop_bad(image, x1, y1, x2, y2):                   # 구역만 자르기
    return image[x1:x2, y1:y2]

def empty_bad(image):                                  # 결과 사진과 설명, 두 개를 보여 줄 함수
    if image is None:
        return "사진을 먼저 올려 주세요"
    return image, "완료"

photo = np.full((20, 30, 3), 200, np.uint8)            # 가로 30, 세로 20, 밝기 200

# 여기에 코드를 작성하세요
