from pathlib import Path  # 실행 폴더와 관계없이 원본을 찾는다.
import cv2  # 사진 읽기와 색 변환에 사용한다.

data = Path(__file__).resolve().parents[2] / "data"  # 프로젝트의 data 폴더를 찾는다.
path = data / "cctv_orange.png"  # 주황색 설비 덮개가 있는 사진을 고른다.
img = cv2.imread(str(path))  # 사진을 BGR로 읽는다.
if img is None:  # 사진이 없으면 멈춘다.
    raise FileNotFoundError(path)  # 확인할 경로를 알려 준다.
points = {  # 지점별로 가로 x와 세로 y를 기록한다.
    "안전모": (70, 114),  # 작업자의 머리
    "조끼": (70, 140),  # 작업자의 상체
    "작업 바지": (70, 185),  # 작업자의 하체
    "노란 선": (100, 101),  # 위쪽 통로 경계
    "설비 덮개": (265, 175),  # 오른쪽 설비 중앙
    "통로 바닥": (120, 170),  # 작업자 옆 바닥
}  # 딕셔너리의 입력 순서가 표시 번호가 된다.

def colorname(h, s, v):  # 먼저 만족한 조건에서 판정을 끝낸다.
    if s < 60:  # 채도가 낮으면 색상값을 사용하지 않는다.
        return "무채색"  # 안전모와 바닥이 여기에 해당한다.
    if v < 50:  # 채도가 충분해도 너무 어두운지 확인한다.
        return "어두움"  # 밝기가 부족하면 여기서 끝낸다.
    if 0 <= h <= 4 or h >= 170:  # 빨강은 색상 범위 양 끝에 있다.
        return "빨강"  # 양쪽 범위를 하나로 묶는다.
    if 5 <= h <= 20:  # 주황 구간의 양 끝을 포함한다.
        return "주황"  # 이 색만으로 물체 종류는 알 수 없다.
    if 21 <= h <= 35:  # 노랑 구간을 확인한다.
        return "노랑"  # 통로 경계선의 색이다.
    if 100 <= h <= 130:  # 파랑 구간을 확인한다.
        return "파랑"  # 작업 바지의 색이다.
    return "기타"  # 어느 범위에도 들지 않는 경우다.

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 표시를 그리기 전에 원본을 변환한다.
orange_points = []  # 주황 지점 이름을 모은다.
view = cv2.resize(img, None, fx=3, fy=3)  # 비교 그림은 세 배 크기로 만든다.
offsets = [(-65,-40),(-65,0),(-65,0),(50,-48),(-60,0),(62,0)]  # 번호가 지점을 가리지 않게 옮긴다.
for i, (name, (x, y)) in enumerate(points.items(), 1):  # 순서대로 번호를 붙인다.
    h, s, v = hsv[y, x]  # 배열에서는 세로 행을 먼저 넣는다.
    color = colorname(h, s, v)  # 읽은 값으로 색을 판정한다.
    print(f"{name} ({x}, {y}) H {h} S {s} V {v} → {color}")  # 지점별 결과를 출력한다.
    if color == "주황":  # 주황 지점만 고른다.
        orange_points.append(name)  # 이름을 목록에 넣는다.
    center = (3*x+1, 3*y+1)  # 확대된 픽셀의 가운데를 구한다.
    dx, dy = offsets[i-1]  # 번호를 놓을 방향을 찾는다.
    label = (center[0]+dx, center[1]+dy)  # 번호 중심을 계산한다.
    ink = (0, 93, 203) if color == "주황" else (77, 46, 23)  # 주황 두 곳을 따로 강조한다.
    cv2.line(view, center, label, (255,255,255), 2)  # 지점과 번호를 잇는다.
    cv2.circle(view, center, 8, ink, 5)  # 실제 위치를 표시한다.
    cv2.circle(view, center, 10, (255,255,255), 2)  # 흰 테두리를 그린다.
    cv2.circle(view, label, 21, ink, -1)  # 번호 배경을 채운다.
    cv2.putText(view, str(i), (label[0]-9,label[1]+10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)  # 번호를 쓴다.

print(f"주황 지점: {', '.join(orange_points)}")  # 쉼표로 연결한다.
if "조끼" in orange_points and "설비 덮개" in orange_points:  # 두 지점의 판정을 확인한다.
    print("확인: 설비 덮개는 사람이 아니지만 조끼와 같은 주황으로 판정된다.")  # 사진을 보고 확인한 한계다.
out = Path(__file__).resolve().parent / "data/orange/points.png"  # 원본과 다른 위치에 결과를 저장한다.
out.parent.mkdir(parents=True, exist_ok=True)  # 결과 폴더를 준비한다.
if not cv2.imwrite(str(out), view):  # 저장을 확인한다.
    raise OSError(out)  # 실패한 경로를 알려 준다.
