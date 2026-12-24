import numpy as np
 
def brighten(image, value):
    return np.clip(image.astype(int) + value, 0, 255).astype(np.uint8)
 
original = np.array([60, 120, 200], dtype=np.uint8)     # 어두운 곳, 중간, 밝은 곳
 
step = original                                  # 결과를 다음 입력으로 쓴다
for value in [40, 80, 0]:                        # 슬라이더를 40, 80, 0으로 움직였다
    step = brighten(step, value)
    print(f"이어서 계산  밝기 {value:2}: {step}")
 
for value in [40, 80, 0]:                        # 언제나 원본에서 시작한다
    print(f"원본에서 계산 밝기 {value:2}: {brighten(original, value)}")