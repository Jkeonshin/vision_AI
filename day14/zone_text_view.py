from pathlib import Path  # 실행 위치가 달라도 파일을 찾는다.
import cv2  # 글자 크기를 재고 화면에 표시한다.

here = Path(__file__).resolve().parent  # 코드가 있는 폴더를 찾는다.
root = here if (here / "data/cctv_day.png").exists() else here.parent.parent  # 압축본과 수업 폴더를 구분한다.
path = root / "data/cctv_day.png"  # 주간 사진 경로를 만든다.
img = cv2.imread(str(path))  # 사진을 BGR 순서로 읽는다.
if img is None:  # 사진을 읽지 못하면 멈춘다.
    raise FileNotFoundError(path)  # 확인할 파일을 알려 준다.
view = img.copy()  # 원본을 보존하고 복사본에 표시한다.
text = "DANGER ZONE"  # 위험구역 안내 문구를 정한다.
font = cv2.FONT_HERSHEY_SIMPLEX  # 영문 글꼴을 고른다.
scale, thick = 0.5, 1  # 글자 배율과 획 두께를 정한다.
x, y = 180, 126  # 글자가 시작할 기준선의 왼쪽 좌표다.
(tw, th), base = cv2.getTextSize(text, font, scale, thick)  # 가로, 세로, 기준선 아래 공간을 잰다.
print("글자 가로", tw, "세로", th, "아래 여백", base)  # 측정값을 픽셀 단위로 확인한다.
top = y - th - 4  # 위로 글자 높이만큼 올라간 뒤 4픽셀을 더 확보한다.
bottom = y + base  # 아래쪽으로 기준선 아래 공간을 확보한다.
right = x + tw  # 글자 폭을 더해 배경의 오른쪽 좌표를 구한다.
cv2.rectangle(view, (x, top), (right, bottom), (0, 0, 255), -1)  # 빨간 배경을 먼저 채운다.
bg = view.copy()  # 비교용으로 배경만 있는 상태를 남긴다.
cv2.putText(view, text, (x, y), font, scale, (255, 255, 255), thick)  # 같은 설정으로 흰 글자를 쓴다.
print("글자 오른쪽 끝:", right, "/ 화면 가로:", img.shape[1])  # 오른쪽 끝이 화면 안인지 확인한다.
out = here if root == here else root / "data" / "day14" / "text"  # 프로젝트에서는 data 아래에 결과를 모은다.
out.mkdir(parents=True, exist_ok=True)  # 결과 폴더가 없으면 만든다.
pair = cv2.hconcat([bg, view])  # 배경과 완성 화면을 나란히 놓는다.
for name, frame in [("zone_text.png", view), ("comparison.png", pair)]:  # 결과 두 장을 저장한다.
    if not cv2.imwrite(str(out / name), frame):  # 저장 성공 여부를 확인한다.
        raise OSError(out / name)  # 실패한 파일 경로를 알려 준다.
