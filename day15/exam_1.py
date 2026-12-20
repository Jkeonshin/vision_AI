# 목표: 블러 방법 3가지와 임계값 3가지를 조합해 안전모를 빠짐없이 찾으면서 잡음이 가장 적은 설정을 찾는다
# 문제
# 사용할 것 cv2.GaussianBlur, cv2.medianBlur, cv2.threshold · 이중 for문, 딕셔너리, cv2.countNonZero · 슬라이싱, 비교 연산, f
# string
# ① 사진을 흑백으로 읽어 원본·가우시안5 5·중앙값5 세 장을 딕셔너리에 담기
# ② 임계값 160, 200, 240마다 이진화하기
# ③ 안전모 두 개288칸 에서 찾은 칸 수와 바닥2600칸 에서 잘못 잡힌 칸 수 출력
# ④ 안전모를 90 이상 찾고 바닥이 0칸인 조합을 리스트에 모으기
# ⑤ 통과한 조합과 블러 없이 이진화할 때의 문제를 한 줄로 출력
# 확인: 원본은 모든 임계값에서 바닥에 잡음이 남고, 중앙값 블러는 바닥이 0칸이 된다

# ■ 출력 예
#   원본 160: 안전모 283 / 288, 바닥 23
#   원본 200: 안전모 283 / 288, 바닥 23
#   원본 240: 안전모 273 / 288, 바닥 23
#   가우시안 160: 안전모 288 / 288, 바닥 4
#   가우시안 200: 안전모 268 / 288, 바닥 0
#   가우시안 240: 안전모 101 / 288, 바닥 0
#   중앙값 160: 안전모 265 / 288, 바닥 0
#   중앙값 200: 안전모 265 / 288, 바닥 0
#   중앙값 240: 안전모 260 / 288, 바닥 0
#   통과: [('가우시안', 200), ('중앙값', 160), ('중앙값', 200), ('중앙값', 240)]
#   정리: 블러 없이 이진화하면 흰 점 잡음이 임계값과 상관없이 그대로 남는다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다


import cv2

# 주어진 데이터
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]   # 안전모 두 개 (x1, y1, x2, y2)
floor = (20, 215, 150, 235)                            # 아무것도 없는 바닥

if gray is None:                                                         # 사진을 제대로 읽었는지 확인한다.
    raise FileNotFoundError("사진을 읽을 수 없습니다. data/cctv_noise.png")  # 읽지 못한 경로를 알려 준다.


def count_white(binary, box):                                            # 지정한 영역에서 흰 픽셀 수를 센다.
    x1, y1, x2, y2 = box                                                  # 영역의 시작과 끝 좌표를 꺼낸다.
    region = binary[y1:y2, x1:x2]                                        # 이진 영상을 행과 열 순서로 자른다.
    return cv2.countNonZero(region)                                      # 밝기가 255인 칸의 개수를 반환한다.


images = {                                                               # 블러 방법 세 가지를 딕셔너리에 담는다.
    "원본": gray,                                                        # 블러를 적용하지 않은 사진이다.
    "가우시안": cv2.GaussianBlur(gray, (5, 5), 0),                         # 5×5 가우시안 블러를 적용한다.
    "중앙값": cv2.medianBlur(gray, 5),                                   # 5×5 중앙값 블러를 적용한다.
}
thresholds = (160, 200, 240)                                              # 비교할 임계값 세 가지다.
helmet_total = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in helmets)   # 안전모 두 영역의 전체 칸 수를 구한다.
passed = []                                                              # 조건을 통과한 조합을 담는다.

for name, image in images.items():                                       # 원본과 블러 결과를 차례로 확인한다.
    for threshold in thresholds:                                         # 같은 사진에 임계값 세 가지를 적용한다.
        _, binary = cv2.threshold(image, threshold, 255, cv2.THRESH_BINARY)  # 임계값보다 밝은 칸만 255로 바꾼다.
        found = sum(count_white(binary, box) for box in helmets)          # 두 안전모에서 찾은 흰 칸 수를 더한다.
        floor_noise = count_white(binary, floor)                         # 바닥에서 흰색으로 잘못 잡힌 칸 수를 센다.
        print(f"{name} {threshold}: 안전모 {found} / {helmet_total}, 바닥 {floor_noise}")  # 조합별 결과를 출력한다.

        if found / helmet_total >= 0.90 and floor_noise == 0:             # 안전모 검출률이 90% 이상이고 바닥 잡음이 0인지 확인한다.
            passed.append((name, threshold))                             # 통과한 블러 방법과 임계값을 저장한다.

print(f"통과: {passed}")                                                  # 기준을 만족한 조합을 한 줄로 출력한다.
print("정리: 블러 없이 이진화하면 흰 점 잡음이 임계값과 상관없이 그대로 남는다.")  # 이번 비교에서 원본에 공통으로 나타난 결과를 정리한다.
