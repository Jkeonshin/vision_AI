# 안전모 검출률과 오검출 픽셀을 비교해 임계값을 고른다.
# • 사용할 것
# range, cv2.medianBlur, cv2.threshold
# cv2.countNonZero, 비율 계산 csv.writer, os.makedirs, 리스트

# # ── 출력 예──
# 110 검출률 100.0% 오검출 68365 제외
# 130 검출률 98.3% 오검출 42371 제외
# 150 검출률 92.0% 오검출 18321 제외
# 170 검출률 92.0% 오검출 2376 제외
# 190 검출률 92.0% 오검출 5 사용 가능
# 210 검출률 92.0% 오검출 0 사용 가능
# 230 검출률 92.0% 오검출 0 사용 가능
# 250 검출률 0.0% 오검출 0 제외
# 사용 가능한 구간: 190 ~ 230
# 선택: 210 - 구간의 가운데라 밝기가 조금 변해도 여유가 있다


import os  # 저장할 폴더를 만들고 경로를 연결한다.
import csv  # 임계값별 결과를 표로 저장한다.
from pathlib import Path  # 실행할 때마다 같은 프로젝트 경로를 찾는다.
import cv2  # 흑백 사진에서 잡음을 줄이고 밝은 칸을 센다.

# 주어진 데이터
root = Path(__file__).resolve().parents[2]  # work/day15에서 두 단계 위로 올라간다.
path = root / "data" / "cctv_noise.png"  # 실습에 쓰는 원본 사진이다.
gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 밝기만 읽어 한 채널로 만든다.
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]   # 안전모 (x1, y1, x2, y2)
window = (228, 8, 302, 52)                             # 창문
FOLDER = os.path.join(root, "safety_note", "day15")  # 프로젝트 아래 실습 기록 폴더를 정한다.

# 사진을 확인한 다음 영역별 흰 칸을 센다.
if gray is None:                                                          # 실습 사진을 제대로 읽었는지 확인한다.
    raise FileNotFoundError(path)        # 사진을 읽지 못하면 파일 경로를 알린다.


def count_white(binary, box):                                             # 지정한 사각형 안의 흰 픽셀을 센다.
    x1, y1, x2, y2 = box                                                   # 사각형의 왼쪽 위와 오른쪽 아래 좌표를 꺼낸다.
    return cv2.countNonZero(binary[y1:y2, x1:x2])                          # 해당 영역을 잘라내고 흰 칸 수를 반환한다.


blurred = cv2.medianBlur(gray, 5)                                          # 5×5 중앙값 블러로 점 잡음을 줄인다.
helmet_total = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in helmets)    # 안전모 두 영역의 전체 픽셀 수를 구한다.
min_detection_rate = 0.90                                                 # 안전모 영역의 90% 이상이 검출되어야 한다.
max_false_pixels = 10                                                     # 안전모와 창문 밖에서 검출된 픽셀을 10개까지 허용한다.
usable = []                                                               # 두 기준을 모두 충족한 임계값을 모은다.

os.makedirs(FOLDER, exist_ok=True)                                        # CSV를 저장할 폴더가 없으면 만든다.
csv_path = os.path.join(FOLDER, "threshold_log.csv")                       # 임계값별 결과를 기록할 파일 경로를 만든다.
with open(csv_path, "w", newline="", encoding="utf-8") as file:           # 한글이 포함된 CSV를 쓰기 모드로 연다.
    writer = csv.writer(file)                                             # 결과를 CSV 형식으로 기록한다.
    writer.writerow(["임계값", "검출률(%)", "오검출 픽셀", "판정"])          # CSV의 열 제목을 기록한다.
    for threshold in range(110, 251, 20):                                  # 110부터 250까지 20씩 높여 시험한다.
        _, binary = cv2.threshold(blurred, threshold, 255, cv2.THRESH_BINARY)  # 임계값보다 밝은 픽셀만 흰색으로 바꾼다.
        helmet_count = sum(count_white(binary, box) for box in helmets)    # 안전모 두 곳의 흰 픽셀 수를 합한다.
        window_count = count_white(binary, window)                         # 오검출 계산에서 제외할 창문 픽셀을 센다.
        false_pixels = cv2.countNonZero(binary) - helmet_count - window_count  # 전체에서 안전모와 창문 검출 수를 뺀다.
        detection_rate = helmet_count / helmet_total                       # 안전모 영역 중 검출된 비율을 구한다.

        if detection_rate >= min_detection_rate and false_pixels <= max_false_pixels:  # 검출률과 오검출 기준을 함께 확인한다.
            usable.append(threshold)                                       # 사용할 수 있는 임계값을 저장한다.
            status = "사용 가능"                                           # 두 조건을 모두 충족한 경우다.
        else:                                                              # 어느 한 조건이라도 기준을 벗어난 경우다.
            status = "제외"                                                # 이 임계값을 사용 가능 목록에서 제외한다.

        print(f"{threshold} 검출률 {detection_rate:.1%} 오검출 {false_pixels} {status}")  # 임계값별 결과를 화면에 출력한다.
        writer.writerow([threshold, f"{detection_rate * 100:.1f}", false_pixels, status])  # 같은 내용을 CSV에 기록한다.

if usable:                                                                 # 사용 가능한 임계값이 하나 이상인지 확인한다.
    start, end = usable[0], usable[-1]                                     # 가능한 구간의 시작과 끝을 가져온다.
    midpoint = (start + end) / 2                                            # 구간의 가운데 값을 구한다.
    selected = min(usable, key=lambda threshold: abs(threshold - midpoint))  # 시험한 값 중 구간의 가운데에 가장 가까운 값을 고른다.
    print(f"사용 가능한 구간: {start} ~ {end}")                              # 사용할 수 있는 임계값 범위를 출력한다.
    print(f"선택: {selected} - 구간의 가운데라 밝기가 조금 변해도 여유가 있다")  # 선택한 값과 이유를 출력한다.
else:                                                                       # 사용 가능한 값이 없으면 선택을 건너뛴다.
    print("사용 가능한 구간: 없음")                                         # 조회한 모든 임계값이 제외되었음을 알린다.
