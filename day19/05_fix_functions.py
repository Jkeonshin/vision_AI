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

def bright_good(image, value):                           # 밝기 더하기 오류를 고친 함수
    changed = image.astype(np.float32) + value            # 오버플로가 나지 않도록 실수형으로 밝기를 더함
    return np.clip(changed, 0, 255).astype(np.uint8)      # 값을 0~255로 제한하고 이미지 자료형으로 변환


def draw_good(image):                                     # 원본을 보존하면서 구역을 그리는 함수
    result = image.copy()                                 # 원본이 바뀌지 않도록 사진을 복사
    cv2.rectangle(result, (2, 2), (6, 4), (255, 0, 0), 1)  # 복사한 사진에 사각형을 그림
    return result                                         # 원본이 아닌 복사본을 반환


def crop_good(image, x1, y1, x2, y2):                    # 가로와 세로 순서를 고친 자르기 함수
    return image[y1:y2, x1:x2]                            # 배열은 세로(y)를 먼저 자르고 가로(x)를 자름


def empty_good(image):                                    # 결과 사진과 설명을 함께 반환하는 함수
    if image is None:                                     # 사진이 없는지 확인
        return None, "사진을 먼저 올려 주세요"                # 출력 두 개에 맞게 빈 사진과 안내 문구를 반환
    return image, "완료"                                  # 사진이 있으면 사진과 완료 문구를 반환


bright_input = photo[:1, :1].copy()                      # 밝기 시험용으로 밝기 200인 픽셀을 준비
bright_bad_result = bright_bad(bright_input, 100)        # 잘못된 밝기 함수를 같은 입력에 적용
bright_good_result = bright_good(bright_input, 100)      # 고친 밝기 함수를 같은 입력에 적용
bright_bad_ok = bright_bad_result[0, 0, 0] == 255        # 잘못된 결과가 올바른 최대 밝기인지 확인
bright_good_ok = bright_good_result[0, 0, 0] == 255      # 고친 결과가 올바른 최대 밝기인지 확인
print(f"밝기: 고치기 전 {'맞음' if bright_bad_ok else '틀림'} → 고친 뒤 {'맞음' if bright_good_ok else '틀림'}")  # 밝기 시험 결과를 출력
print(f"200 + 100 = {bright_bad_result[0, 0, 0]} (고치기 전) / {bright_good_result[0, 0, 0]} (고친 뒤)")  # 밝기 실제 값을 출력


draw_bad_input = photo.copy()                             # 잘못된 그리기 시험용 원본을 준비
draw_bad_before = draw_bad_input.copy()                   # 잘못된 함수 실행 전 사진을 복사
draw_bad(draw_bad_input)                                  # 원본을 바꾸는 함수를 실행
draw_bad_ok = np.array_equal(draw_bad_input, draw_bad_before)  # 원본이 그대로인지 확인
draw_good_input = photo.copy()                            # 고친 그리기 시험용 원본을 준비
draw_good_before = draw_good_input.copy()                 # 고친 함수 실행 전 사진을 복사
draw_good(draw_good_input)                                # 복사본에 그리는 함수를 실행
draw_good_ok = np.array_equal(draw_good_input, draw_good_before)  # 원본이 보존되었는지 확인
print(f"그리기: 고치기 전 {'맞음' if draw_bad_ok else '틀림'} → 고친 뒤 {'맞음' if draw_good_ok else '틀림'}")  # 그리기 시험 결과를 출력


crop_coordinates = (2, 3, 7, 7)                          # 가로 5, 세로 4가 되는 자르기 좌표를 준비
crop_bad_result = crop_bad(photo, *crop_coordinates)      # 잘못된 자르기 함수를 실행
crop_good_result = crop_good(photo, *crop_coordinates)    # 고친 자르기 함수를 실행
crop_bad_ok = crop_bad_result.shape == (4, 5, 3)          # 잘못된 결과의 세로와 가로 크기를 확인
crop_good_ok = crop_good_result.shape == (4, 5, 3)        # 고친 결과의 세로와 가로 크기를 확인
print(f"자르기: 고치기 전 {'맞음' if crop_bad_ok else '틀림'} → 고친 뒤 {'맞음' if crop_good_ok else '틀림'}")  # 자르기 시험 결과를 출력


empty_bad_result = empty_bad(None)                        # 사진이 없는 입력을 잘못된 함수에 전달
empty_good_result = empty_good(None)                      # 사진이 없는 입력을 고친 함수에 전달
empty_bad_ok = empty_bad_result == (None, "사진을 먼저 올려 주세요")  # 잘못된 결과가 두 값인지 확인
empty_good_ok = empty_good_result == (None, "사진을 먼저 올려 주세요")  # 고친 결과가 두 값인지 확인
print(f"빈 입력: 고치기 전 {'맞음' if empty_bad_ok else '틀림'} → 고친 뒤 {'맞음' if empty_good_ok else '틀림'}")  # 빈 입력 시험 결과를 출력
