from pathlib import Path  # 실행 위치가 달라도 사진을 찾는다.
import cv2  # 흑백 변환과 픽셀 계산에 쓴다.

root = Path(__file__).resolve().parents[2]  # work/day15에서 프로젝트로 올라간다.
path = root / "data" / "cctv_noise.png"  # 교재에서 사용한 사진 경로다.
gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 색 대신 밝기만 읽는다.
if gray is None:  # 파일을 읽지 못하면 여기서 멈춘다.
    raise FileNotFoundError(f"사진을 읽을 수 없습니다. {path}")  # 필요한 경로를 알려 준다.
gray = cv2.medianBlur(gray, 5)  # 5×5 중앙값으로 흰 점과 검은 점을 줄인다.
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]  # 두 안전모의 (x1, y1, x2, y2)다.

print("임계값 | 안전모 (288칸) | 그 밖")  # 두 영역은 14×12칸과 12×10칸이다.
for t in [80, 120, 160, 200, 250]:  # 임계값만 바꾸며 다섯 번 비교한다.
    _, binary = cv2.threshold(gray, t, 255, cv2.THRESH_BINARY)  # t보다 밝으면 255, 같거나 어두우면 0이다.
    found = 0  # 새 임계값마다 안전모 안의 개수를 초기화한다.
    for x1, y1, x2, y2 in helmets:  # 안전모 두 곳을 차례로 살핀다.
        found += cv2.countNonZero(binary[y1:y2, x1:x2])  # 행과 열 순서로 잘라 흰 칸을 더한다.
    other = cv2.countNonZero(binary) - found  # 화면 전체에서 안전모 안의 흰 칸을 뺀다.
    print(f"{t:6} | {found:14} | {other}")  # 안전모 두 곳을 다 센 뒤 한 줄을 출력한다.
