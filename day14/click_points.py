from pathlib import Path  # 실행한 폴더와 관계없이 사진을 찾는다.
import cv2  # 사진을 확대하고 마우스 입력을 받는다.

SCALE = 2  # 가로와 세로를 각각 두 배로 늘린다.
here = Path(__file__).resolve().parent  # 현재 코드가 있는 폴더를 찾는다.
root = here if (here / "data/cctv_day.png").exists() else here.parent.parent  # 압축본과 수업 프로젝트를 구분한다.
path = root / "data/cctv_day.png"  # 주간 사진의 경로를 만든다.
img = cv2.imread(str(path))  # 원본 사진을 읽는다.
if img is None:  # 사진을 읽지 못하면 멈춘다.
    raise FileNotFoundError(path)  # 확인할 경로를 알려 준다.
big = cv2.resize(img, None, fx=SCALE, fy=SCALE)  # 320×240을 640×480으로 확대한다.
points = []  # 원본 기준 꼭짓점을 클릭한 순서대로 담는다.

def on_mouse(event, x, y, flags, param):  # 창에서 마우스 이벤트가 생기면 OpenCV가 호출한다.
    if event == cv2.EVENT_LBUTTONDOWN:  # 왼쪽 버튼을 누른 순간에만 처리한다.
        points.append([x // SCALE, y // SCALE])  # 배율로 나눈 몫을 원본 좌표로 저장한다.
        cv2.circle(big, (x, y), 5, (0, 255, 255), -1)  # 확대 화면의 클릭 위치에 노란 점을 그린다.
        cv2.imshow("click points", big)  # 새 점까지 보이도록 화면을 갱신한다.

cv2.imshow("click points", big)  # 먼저 창을 띄운다.
cv2.setMouseCallback("click points", on_mouse)  # 이 창에 마우스 처리 함수를 연결한다.
cv2.waitKey(0)  # 점을 다 찍고 키를 누를 때까지 기다린다.
cv2.destroyAllWindows()  # 열린 OpenCV 창을 닫는다.
print("꼭짓점", len(points), "개:", points)  # 원본 기준 좌표를 출력한다.
if len(points) < 3:  # 점 개수가 부족한지 확인한다.
    print("다각형은 점이 3개 이상 필요합니다.")  # 최소 개수를 안내한다.
