# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 안전 현장 데이터 4종을 NumPy 배열로 만들고 shape, ndim, size, dtype을 한 줄씩 출력한다.
import numpy as np  # 리스트를 배열로 바꾸고 형태와 자료형을 읽으려고 가져온다


def describe(arr, name):
    print(  # 네 속성을 한 줄로 모아 배열끼리 비교하려고 출력한다
        f"{name}: shape={arr.shape} ndim={arr.ndim} size={arr.size} dtype={arr.dtype}"
    )


def build_sign():
    rows = [  # 가운데 행과 가운데 열만 255인 5x5 십자를 값으로 적는다
        [0, 0, 255, 0, 0],  # 위쪽은 가운데 열만 밝다
        [0, 0, 255, 0, 0],  # 가운데 행 바로 위도 가운데 열만 밝다
        [255, 255, 255, 255, 255],  # 가운데 행은 가로 전체가 밝다
        [0, 0, 255, 0, 0],  # 가운데 행 바로 아래는 가운데 열만 밝다
        [0, 0, 255, 0, 0],  # 아래쪽은 가운데 열만 밝다
    ]
    return np.array(rows, dtype=np.uint8)  # 픽셀 값이라 부호 없는 8비트로 고정한다


def main():
    scores = np.array([78, 92, 65, 85, 70])  # 작업자 5명 점수는 한 줄짜리 1차원 배열이다
    zone_week = np.array(                    # 3구역의 월~금 위반 건수는 행 3, 열 5인 2차원 배열이다
        [[3, 1, 4, 2, 0], [2, 2, 1, 5, 3], [0, 1, 0, 1, 2]]
    )
    sign = build_sign()                      # 5x5 흑백 십자 표지를 uint8 배열로 만든다
    mixed = np.array([1, 2.5, 3])            # 정수와 소수가 섞이면 NumPy가 float64로 맞춘다
    describe(scores, "점수")
    describe(zone_week, "위반")
    describe(sign, "표지")
    describe(mixed, "섞인 값")
    print(f"행 {zone_week.shape[0]}, 열 {zone_week.shape[1]}")

if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 네 배열을 출력한다
    main()

