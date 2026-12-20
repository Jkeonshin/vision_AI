from pathlib import Path  # 실행 위치가 달라도 프로젝트 폴더를 찾는다.
import cv2  # 사진을 읽고 두 종류의 블러를 적용한다.

root = Path(__file__).resolve().parents[2]  # work/day15에서 두 단계 올라간다.
path = root / "data" / "cctv_noise.png"  # 점 잡음이 있는 원본 사진을 지정한다.
gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)  # 밝기만 담은 흑백 배열로 읽는다.
if gray is None:  # 사진이 없으면 블러를 실행하기 전에 멈춘다.
    raise FileNotFoundError(f"사진을 읽을 수 없습니다. {path}")  # 확인할 경로를 알려 준다.

gauss = cv2.GaussianBlur(gray, (5, 5), 0)  # 중심에 가까운 칸에 더 큰 가중치를 준다.
median = cv2.medianBlur(gray, 5)  # 주변 25개의 밝기를 정렬해 13번째 값을 쓴다.
for name, img in [("원본", gray), ("가우시안", gauss), ("중앙값", median)]:  # 세 장을 같은 기준으로 비교한다.
    floor = img[215:235, 20:150]  # 바닥에서 세로 20칸과 가로 130칸을 자른다.
    print(f"{name}: 바닥 최소 {floor.min()} 최대 {floor.max()} 표준편차 {floor.std():.1f}")  # 밝기의 범위와 흩어진 정도를 확인한다.

part = gray[210:215, 30:35]  # 원본에서 흰 점을 중심으로 5×5칸을 자른다.
print(part)  # 25개 밝기 값을 그대로 본다.
print("평균:", round(part.mean(), 1), "/ 가운데 값:", median[212, 32])  # 단순 평균과 같은 위치의 중앙값을 비교한다.
