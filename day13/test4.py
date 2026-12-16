# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 실행 위치와 관계없이 workspace/data를 찾는다.
_data = _file.parents[2] / "data"
if not _data.is_dir():  # work만 따로 복사한 경우
    _data = _file.parents[1] / "data"

def image_path(name):
    path = _data / name
    if not path.is_file():
        path = _file.parents[1] / "inputs" / name
    return str(path)


# 목표: 2배 화면에서 마우스로 구역을 고르고, 원본 좌표의 박스와 자른 화면을 보여 준다.
import cv2  # 이미지 읽기, 확대, 구역 선택, 박스 그리기에 쓴다


def mark(img, boxes):  # 원본을 건드리지 않고 박스만 그린 사본을 만든다
    drawn = img.copy()  # 표시용 사본이라 원본 픽셀은 그대로 둔다
    for x1, y1, x2, y2 in boxes:  # 박스는 왼쪽 위, 오른쪽 아래 좌표다
        cv2.rectangle(drawn, (x1, y1), (x2, y2), (0, 255, 0), 2)  # 고른 구역 테두리를 초록으로 그린다
    return drawn  # 테두리가 들어간 이미지를 돌려준다


def show(images):  # 이름과 이미지를 짝지어 창으로 보여 준다
    for title, image in images.items():  # 원본+박스와 자른 구역을 차례로 연다
        cv2.imshow(title, image)  # 창 이름은 영문이라 깨지지 않는다
    cv2.waitKey(0)  # 키를 누를 때까지 두 창을 유지한다
    cv2.destroyAllWindows()  # 확인이 끝나면 창을 모두 닫는다


img = cv2.imread(image_path("cctv_day.png"))  # 주간 CCTV 원본을 읽는다
if img is None:  # 경로가 틀리면 아래 좌표 계산을 하지 않는다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 없는 파일임을 바로 알린다

SCALE = 2  # 작은 원본을 2배로 키워 마우스로 고르기 쉽게 한다
big = cv2.resize(img, None, fx=SCALE, fy=SCALE)  # 보여 주는 화면만 키운다
x, y, bw, bh = cv2.selectROI("drag zone + Enter", big)  # 드래그 후 Enter면 x, y, 가로, 세로가 나온다
cv2.destroyAllWindows()  # 선택 창을 닫고 좌표만 남긴다
print(f"선택 (x, y, 가로, 세로): {(x, y, bw, bh)}")  # 키운 화면 기준 선택 결과를 출력한다

if bw == 0 or bh == 0:  # c로 취소하면 가로와 세로가 0이다
    print("선택을 취소했습니다")  # 구역이 없으면 좌표 변환을 하지 않는다
else:  # 드래그한 구역이 있을 때만 원본 좌표로 바꾼다
    box = [x // SCALE, y // SCALE, (x + bw) // SCALE, (y + bh) // SCALE]  # 2배 좌표를 나눠 원본 좌표로 되돌린다
    print(f"원본 좌표 (x1, y1, x2, y2): {box}")  # 저장에 쓸 원본 좌표를 출력한다
    x1, y1, x2, y2 = box  # 자른 화면의 시작과 끝이다
    show({"original + box": mark(img, boxes=[box]), "selected": img[y1:y2, x1:x2]})  # 박스 표시와 자른 구역을 함께 본다
