# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 신뢰도와 픽셀의 자료형을 바꾸고, uint8이 255를 넘으면 0부터 다시 세는지 확인한다.
import numpy as np  # 배열의 자료형을 바꾸고 칸마다 계산하려고 가져온다

conf = np.array([0.92, 0.78, 0.65, 0.41])  # 탐지 신뢰도 네 개를 실수 배열로 만든다
percent = (conf * 100).astype(np.int64)  # 100을 곱한 뒤 소수점을 버려 정수 퍼센트로 만든다
print(f"퍼센트: {percent} {percent.dtype}")  # 정수 퍼센트와 그 자료형을 한 줄에 출력한다

ratio = percent.astype(np.float64) / 100  # 정수를 실수로 되돌린 다음 100으로 나눠 비율로 되돌린다
print(f"다시 실수: {ratio}")  # 나눈 값이 처음 신뢰도와 같은지 본다

pixels = np.array([0, 100, 200, 250], dtype=np.uint8)  # 밝기는 0부터 255만 담는 uint8로 만든다
print(f"픽셀: {pixels} {pixels.dtype}")  # uint8 픽셀 값과 자료형을 출력한다

added_u8 = pixels + 10  # uint8에 10을 더하면 255를 넘는 수는 256을 빼고 나머지만 남는다
added_i64 = pixels.astype(np.int64) + 10  # int64로 넓히면 260처럼 255를 넘는 수가 그대로 남는다
print(f"uint8 + 10: {added_u8}")  # 넘치는 칸이 어떻게 접히는지 본다
print(f"int64 + 10: {added_i64}")  # 같은 덧셈을 넓은 정수로 한 결과와 나란히 비교한다

for index in range(len(pixels)):  # 칸 번호는 0부터 픽셀 개수만큼 차례로 본다
    if added_u8[index] != added_i64[index]:  # 두 덧셈 결과가 다른 칸만 집어낸다
        origin = int(pixels[index])  # 원래 밝기를 일반 정수로 꺼내 출력 글자가 깔끔하게 나오게 한다
        print(f"{index}번 칸 : {origin} + 10 → uint8 {added_u8[index]} / int64 {added_i64[index]}")  # 자료형마다 10을 더한 결과가 어떻게 갈라졌는지 적는다
