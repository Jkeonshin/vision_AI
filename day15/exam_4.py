

# 면적 기준을 바꿔 결과를 기록하고, 작업자 두 명의 조끼만 남는 기준을 골라 사각형과 번호를 표시한다
# 문제
# 사용할 것 cv2.findContours, cv2.contourArea, cv2.boundingRect · cv2.rectangle, cv2.putText, 리스트 컴프리헨션 · if, for문,
# enumerate
# ① 조끼 색 마스크에서 윤곽선을 찾아 전체 개수 출력
# ② 면적 기준 0, 50, 200, 600마다 통과한 개수 출력
# ③ 통과한 영역이 정확히 2개인 기준 중 가장 작은 값을 선택
# ④ 선택한 기준을 통과한 영역에 초록 사각형과 번호1, 2를 그리기
# ⑤ 영역마다 번호, 넓이, 중심 좌표를 출력하고 vestboxes.png로 저장
# 확인: 전체 24개, 기준 50을 선택하면 2개 기준 600은 작업자 2를 놓친다

# ■ 출력 예
#   전체 영역: 24
#   기준 0: 24개
#   기준 50: 2개
#   기준 200: 2개
#   기준 600: 1개
#   선택한 기준: 50
#   1번 넓이 510.0 중심 (198, 177)
#   2번 넓이 931.0 중심 (70, 145)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

from pathlib import Path  # 실행 파일 위치에서 프로젝트 폴더를 찾는다.

import numpy as np  # 조끼 색 범위를 숫자 배열로 만든다.
import cv2  # 윤곽선을 찾고 번호와 사각형을 그린다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 두 단계 올라가 data 폴더를 찾는다.
path = data / "cctv_noise.png"  # 점 잡음이 섞인 CCTV 사진을 선택한다.
img = cv2.imread(str(path))  # 사진을 BGR 순서로 읽는다.
if img is None:  # 사진을 열지 못했는지 확인한다.
    raise FileNotFoundError(path)  # 읽지 못한 사진의 경로를 알려 준다.
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상, 채도, 밝기로 변환한다.
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 주황색 범위에 든 픽셀만 흰색으로 표시한다.
limits = [0, 50, 200, 600]                             # 시험할 면적 기준
EXPECTED = 2                                           # 사진 속 조끼 수

# 같은 윤곽선에 네 가지 기준을 적용한다.
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 조끼 색 마스크에서 바깥 윤곽선을 찾는다.
print(f"전체 영역: {len(contours)}")                                      # 필터를 적용하기 전 영역 개수를 출력한다.

regions = [(contour, cv2.contourArea(contour)) for contour in contours]     # 윤곽선과 넓이를 한 쌍으로 저장한다.
passed_by_limit = {}                                                      # 면적 기준마다 통과한 영역 목록을 보관한다.
for limit in limits:                                                       # 주어진 면적 기준을 하나씩 시험한다.
    passed = [(contour, area) for contour, area in regions if area >= limit]  # 넓이가 기준 이상인 영역만 남긴다.
    passed_by_limit[limit] = passed                                        # 현재 기준의 결과를 저장한다.
    print(f"기준 {limit}: {len(passed)}개")                                # 현재 기준을 통과한 영역 수를 출력한다.

valid_limits = [limit for limit, passed in passed_by_limit.items() if len(passed) == EXPECTED]  # 조끼 수와 정확히 일치하는 기준을 고른다.
if valid_limits:                                                           # 조건에 맞는 면적 기준이 있는지 확인한다.
    selected = min(valid_limits)                                           # 조건에 맞는 가장 작은 기준을 선택한다.
    print(f"선택한 기준: {selected}")                                      # 선택한 면적 기준을 출력한다.

    view = img.copy()                                                      # 사각형과 번호를 그릴 원본 사진의 사본을 만든다.
    green = (0, 255, 0)                                                    # OpenCV의 BGR 순서로 초록색을 지정한다.
    for number, (contour, area) in enumerate(passed_by_limit[selected], start=1):  # 남은 영역에 1번부터 번호를 붙인다.
        x, y, width, height = cv2.boundingRect(contour)                     # 영역을 둘러싼 사각형의 위치와 크기를 구한다.
        center = (x + width // 2, y + height // 2)                          # 사각형의 가로·세로 중간을 중심 좌표로 잡는다.
        cv2.rectangle(view, (x, y), (x + width - 1, y + height - 1), green, 2)  # 영역 둘레에 초록 사각형을 그린다.
        label_origin = (x, max(12, y - 5))                                 # 번호가 사진 위로 잘리지 않도록 시작점을 정한다.
        cv2.putText(view, str(number), label_origin, cv2.FONT_HERSHEY_SIMPLEX, 0.5, green, 2, cv2.LINE_AA)  # 사각형 위에 번호를 쓴다.
        print(f"{number}번 넓이 {area:.1f} 중심 {center}")                 # 번호와 넓이, 중심 좌표를 출력한다.

    output = Path(__file__).resolve().parent / "data/vestboxes.png"
    output.parent.mkdir(parents=True, exist_ok=True)  # 선택한 기준의 결과만 data 폴더에 남긴다.
    if not cv2.imwrite(str(output), view):                             # 번호와 사각형을 그린 사진을 저장한다.
        raise OSError(f"저장 실패: {output}")               # 저장에 실패하면 파일명을 알린다.
else:                                                                      # 정확한 조끼 수를 남긴 기준이 없는 경우다.
    print(f"영역이 정확히 {EXPECTED}개 남는 기준이 없습니다.")               # 기준을 선택할 수 없는 이유를 출력한다.
