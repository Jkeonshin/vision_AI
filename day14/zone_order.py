from pathlib import Path  # 실행 위치와 관계없이 사진을 찾는다.
import numpy as np  # 꼭짓점과 마스크를 배열로 만든다.
import cv2  # 다각형을 채우고 두 사진을 섞는다.

here = Path(__file__).resolve().parent  # 이 파일이 있는 폴더를 찾는다.
root = here if (here / "data/cctv_day.png").exists() else here.parent.parent  # 압축본 또는 수업 프로젝트를 찾는다.
path = root / "data/cctv_day.png"  # 주간 CCTV 사진의 위치를 정한다.
img = cv2.imread(str(path))  # 사진을 BGR 순서로 읽는다.
if img is None:  # 사진이 없으면 멈춘다.
    raise FileNotFoundError(path)  # 확인할 경로를 알려 준다.
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 경계를 따라 좌표를 적는다.
polygon = np.array(points, dtype=np.int32)  # 좌표를 정수 배열로 바꾼다.
color = img.copy()  # 원본을 보호하기 위해 사본을 만든다.
cv2.fillPoly(color, [polygon], (0, 0, 255))  # 사본의 위험구역을 빨갛게 채운다.
view = cv2.addWeighted(color, 0.3, img, 0.7, 0)  # 사본 30%와 원본 70%를 섞고 밝기는 더하지 않는다.
x, y = 225, 180  # 위험구역 안 바닥의 한 점을 고른다.
print("원본:", img[y, x])  # 원래 바닥 색을 확인한다.
print("색칠:", color[y, x])  # 사본에서 빨강으로 바뀐 값을 본다.
print("섞은 결과:", view[y, x])  # 같은 위치의 혼합 결과를 본다.
print("구역 밖은 그대로인가:", (view[0:100] == img[0:100]).all())  # 화면 위쪽 100행만 비교한다.

mask = np.zeros(img.shape[:2], dtype=np.uint8)  # 한 칸에 한 값만 갖는 빈 마스크를 만든다.
cv2.fillPoly(mask, [polygon], 255)  # 위험구역을 흰색으로 표시한다.
outside = mask == 0  # 다각형 밖에 있는 모든 점을 선택한다.
print("구역 밖 전체:", outside.sum(), "픽셀", np.array_equal(view[outside], img[outside]))  # 구역 밖의 모든 색을 대조한다.
out = here if root == here else root / "data/day14/blend"  # 프로젝트에서는 data 아래에 저장한다.
out.mkdir(parents=True, exist_ok=True)  # 저장할 폴더를 준비한다.
final = view.copy()  # 혼합 결과를 보존한다.
cv2.polylines(final, [polygon], True, (0, 0, 255), 2)  # 빨간 선으로 경계를 닫는다.
text, font = "DANGER ZONE", cv2.FONT_HERSHEY_SIMPLEX  # 안내 문구와 글꼴을 고른다.
(tw, th), base = cv2.getTextSize(text, font, 0.5, 1)  # 글자 폭과 높이, 아래 여백을 잰다.
cv2.rectangle(final, (180, 126-th-4), (180+tw, 126+base), (0, 0, 255), -1)  # 글자 배경을 채운다.
cv2.putText(final, text, (180, 126), font, 0.5, (255, 255, 255), 1)  # 흰 글자를 마지막에 쓴다.
steps = cv2.hconcat([img, color, view, final])  # 네 단계를 순서대로 이어 붙인다.
for name, frame in [("zone_blend.png", view), ("zone_final.png", final), ("steps.png", steps)]:  # 단계별로 저장한다.
    if not cv2.imwrite(str(out / name), frame):  # 저장 여부를 확인한다.
        raise OSError(out / name)  # 실패한 경로를 알려 준다.
