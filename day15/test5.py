import numpy as np  # 격자 모양의 배열을 만든다.
import cv2  # 흰 영역을 깎거나 부풀린다.


def show(name, mask):  # 마스크를 한 줄씩 글자로 그린다.
    print(name)  # 지금 보여 줄 처리 단계의 이름을 쓴다.
    for row in mask:  # 위에서 아래로 한 행씩 꺼낸다.
        print("".join(["■" if v else "·" for v in row]))  # 255는 네모, 0은 점으로 표시한다.


kernel = np.ones((3, 3), np.uint8)  # 중심과 주변 여덟 칸을 모두 검사한다.

spot = np.zeros((7, 10), np.uint8)  # 세로 7칸, 가로 10칸을 0으로 채운다.
spot[2:5, 2:5] = 255  # 2~4행과 2~4열에 흰색 3×3 물체를 만든다.
spot[3, 8] = 255  # 물체 오른쪽에 흰 점 잡음 한 칸을 추가한다.
show("원본 1", spot)  # 물체 9칸과 잡음 1칸을 확인한다.
show("깎기 erode", cv2.erode(spot, kernel))  # 물체 중심 한 칸만 남는다.
show("깎고 부풀리기 OPEN", cv2.morphologyEx(spot, cv2.MORPH_OPEN, kernel))  # 원본을 깎고 부풀려 잡음을 없앤다.

hole = np.zeros((7, 10), np.uint8)  # 두 번째 검은 마스크를 만든다.
hole[2:5, 2:5] = 255  # 같은 위치에 흰색 물체를 만든다.
hole[3, 3] = 0  # 물체의 중심을 검게 바꿔 구멍을 낸다.
show("원본 2", hole)  # 가운데가 빈 8칸을 확인한다.
show("부풀리기 dilate", cv2.dilate(hole, kernel))  # 가운데가 메워지고 바깥까지 5×5로 커진다.
show("부풀리고 깎기 CLOSE", cv2.morphologyEx(hole, cv2.MORPH_CLOSE, kernel))  # 원본을 부풀리고 깎아 구멍을 메운다.
