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


# 원본과 겹치지 않게 일차와 실습별로 저장한다.
_output = _data / "zones" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

# 마우스로 지정한 구역의 통계
# 목표: 화면에서 위험구역을 마우스로 지정하고, 같은 구역의 주간·야간 밝기 통계를 비교한다
# 문제
# 사용할 것 cv2.resize, cv2.selectROI, cv2.destroyAllWindows · 몫 연산 //, if, 슬라이싱 · mean, std, 비교 마스크 sum ·cv2.IMREAD_GRAYSCALE, cv2.imwrite
# ① 주간 사진을 2배로 키워 selectROI로 설비 주변 위험구역 지정
# ② 취소했으면 안내문만 출력하고, 선택했으면 원본 좌표로 바꿔 출력
# ③ 주간·야간 사진을 흑백으로 읽어 같은 좌표를 자르기
# ④ 사진마다 평균, 표준편차, 200 이상 밝은 픽셀 수 출력
# ⑤ 자른 구역을 zoneday.png, zonenight.png로 저장

# 결과예시: 위험구역 테두리를 따라 드래그하면 원본 좌표가 180, 130, 310, 225 근처로 나온다

import cv2  # 이미지 읽기, 확대, 마우스 구역 선택과 저장에 쓴다

day = cv2.imread(image_path("cctv_day.png"), cv2.IMREAD_GRAYSCALE)  # 주간 사진을 흑백으로 읽는다
if day is None:  # 파일을 읽지 못했으면 확대하기 전에 알려 준다
    raise FileNotFoundError("data/cctv_day.png 파일을 확인하세요.")  # 주간 사진 경로를 안내한다

big = cv2.resize(day, None, fx=2, fy=2)  # 주간 사진의 가로와 세로를 각각 2배로 키운다
x, y, w, h = cv2.selectROI("drag zone + Enter", big)  # 드래그 후 Enter로 구역을 확정하고 c로 취소한다
cv2.destroyAllWindows()  # 구역 선택 창을 닫는다

if w == 0 or h == 0:  # 취소하거나 넓이가 없는 구역을 선택했는지 확인한다
    print("선택을 취소했습니다.")  # 취소했을 때는 이 안내문만 출력한다
else:  # 구역을 선택했을 때만 좌표 변환과 통계 계산을 한다
    x1, y1 = x // 2, y // 2  # 왼쪽 위 좌표를 원본 크기로 되돌린다
    x2, y2 = (x + w) // 2, (y + h) // 2  # 오른쪽 아래 좌표를 원본 크기로 되돌린다
    print(f"원본 좌표 (x1, y1, x2, y2): {x1}, {y1}, {x2}, {y2}")  # 원본 사진에서 사용할 좌표다

    night = cv2.imread(image_path("cctv_night.png"), cv2.IMREAD_GRAYSCALE)  # 야간 사진도 흑백으로 읽는다
    if night is None:  # 야간 사진이 없으면 통계를 계산할 수 없다
        raise FileNotFoundError("data/cctv_night.png 파일을 확인하세요.")  # 야간 사진 경로를 안내한다
    if day.shape != night.shape:  # 같은 좌표를 비교할 두 사진의 크기를 확인한다
        raise ValueError("주간·야간 사진의 크기가 같아야 합니다.")  # 크기가 다르면 비교를 중단한다

    zoneday = day[y1:y2, x1:x2]  # 주간 사진에서 선택한 행과 열 구간을 자른다
    zonenight = night[y1:y2, x1:x2]  # 야간 사진에서도 똑같은 좌표를 자른다
    if zoneday.size == 0:  # 너무 작은 선택이 몫 연산으로 빈 구역이 되었는지 확인한다
        print("선택 구역이 너무 작습니다. 더 크게 선택하세요.")  # 빈 배열의 통계 계산을 막는다
    else:  # 픽셀이 있는 구역의 통계를 출력하고 저장한다
        print(f"주간 평균: {zoneday.mean():.2f}, 표준편차: {zoneday.std():.2f}, 200 이상 밝은 픽셀 수: {(zoneday >= 200).sum()}")  # 주간 밝기 통계다
        print(f"야간 평균: {zonenight.mean():.2f}, 표준편차: {zonenight.std():.2f}, 200 이상 밝은 픽셀 수: {(zonenight >= 200).sum()}")  # 야간 밝기 통계다
        if not cv2.imwrite(str(_output / "zoneday.png"), zoneday):  # 주간 구역을 저장하고 성공 여부를 확인한다
            raise OSError("zoneday.png 저장에 실패했습니다.")  # 저장 실패를 알려 준다
        if not cv2.imwrite(str(_output / "zonenight.png"), zonenight):  # 야간 구역을 저장하고 성공 여부를 확인한다
            raise OSError("zonenight.png 저장에 실패했습니다.")  # 저장 실패를 알려 준다
