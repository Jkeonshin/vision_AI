from pathlib import Path  # 실행 위치가 달라도 사진을 찾는다.
import cv2  # 사진을 읽고 밝기에 따라 흑백으로 나눈다.

data = Path(__file__).resolve().parents[2] / "data"  # work/day15에서 프로젝트의 data로 간다.
for name in ["day", "night"]:  # 낮과 밤에 같은 처리를 반복한다.
    path = data / f"cctv_{name}.png"  # 사진 이름에 day 또는 night를 넣는다.
    gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 한 픽셀을 밝기 한 값으로 읽는다.
    if gray is None:  # 파일을 읽지 못했는지 확인한다.
        raise FileNotFoundError(path)  # 찾을 수 없는 사진의 경로를 알린다.

    _, fixed = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)  # 200보다 밝은 칸만 흰색으로 만든다.
    t, auto = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)  # 자동 기준 t와 흑백 결과를 받는다.

    print(name)  # 지금 비교하는 사진 이름을 출력한다.
    print(" 고정 200 → 밝은 픽셀", cv2.countNonZero(fixed))  # 고정 기준을 넘은 칸을 센다.
    print(" 자동", t, "→ 밝은 픽셀", cv2.countNonZero(auto))  # 자동 기준과 이를 넘은 칸 수를 출력한다.
    print(" 벽 부분이 잡혔나:", auto[30, 100] == 255)  # 벽의 한 점(x=100, y=30)이 흰색인지 확인한다.
