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
_output = _data / "evidence" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)



# 사용할 것 CV2.imread, is None, cv2.imwrite shape, 배열[y, x], cv2.cvtColor(BGR2RGB)•os.makedirs, os.path join, for문, f-string
# ① 파일 3개를 읽고 실패하면 '읽기 실패', 성공하면 크기를 '가로x세로'로 출력
# ② 주간 사진의 조끼(X=70, y=140) 픽셀을 파랑•초록•빨강으로 나눠 출력
# ③ RGB로 바꾼 뒤 같은 픽셀을 다시 출력해 순서가 뒤집혔는지 확인 @ 읽기에 성공한 사진을 evidence 폴더에 cam1.png, cam2.png로 저장
# ⑤ 저장한 파일을 다시 읽어 원본과 완전히 같은지 True / False 출력
# 출력 결과: 실패 1건, 조끼 픽셀 [31 119 242] > [242 119 31], 저장 파일 2개 모두 True

#프롬프트 
# 조건1. (사용할것들) cv2.imread, is None, cv2.imwrite/shape, 배열[y, x], cv2.cvtColor(BGR2RGB) /os.makedirs, os.path join, for문, f-string 만 사용한다
# 조건2. 할일에 있는 내용 출력 
    # 2-1 파일 3개를 읽고 실패하면 '읽기 실패', 성공하면 크기를 '가로x세로'로 출력      
    # 2-2 주간 사진의 조끼(X=70, y=140) 픽셀을 파랑•초록•빨강으로 나눠 출력
    # 2-3 RGB로 바꾼 뒤 같은 픽셀을 다시 출력해 순서가 뒤집혔는지 확인 
    # 2-4 읽기에 성공한 파일을 evidence 폴더에 cam1.png, cam2.png로 저장
    # 2-5 출력 결과: 실패 1건, 조끼 픽셀 [31 119 242] > [242 119 31], 저장 파일 2개 모두 True
# 조건3. 이 밖의 라이브러리나 문법은 사용금지, 데이터 수정금지 
# 조건4. 출력 예) 와 같이 나오도록 한다 



import os                                                      # 폴더와 파일 경로를 다루는 모듈
import cv2                                                     # 이미지를 읽고 저장하는 OpenCV

names = ["cctv_day.png", "compare.png", "missing.png"]           # 정상 파일 2개와 실패 확인용 파일 1개
camera = 1                                                     # 저장 파일 번호를 1부터 시작

for name in names:                                             # 파일 3개를 차례대로 처리
    path = image_path(name)                          # workspace/data 기준의 입력 경로
    img = cv2.imread(path)                                     # 이미지를 BGR 순서로 읽기

    if img is None:                                           # 파일을 읽지 못했는지 확인
        print(f"{name}: 읽기 실패")                            # 실패한 파일 이름과 메시지 출력
        continue                                              # 다음 파일로 넘어가기

    height, width = img.shape[:2]                              # 배열 크기는 세로, 가로 순서
    print(f"{name}: {width}x{height}")                          # 가로x세로 순서로 크기 출력

    if name == "cctv_day.png":                                 # 주간 사진에서만 조끼 픽셀 확인
        b, g, r = img[140, 70]                                 # 좌표는 배열[y, x]로 접근
        print(f"파랑: {b}, 초록: {g}, 빨강: {r}")              # BGR 채널을 각각 출력
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)              # BGR 이미지를 RGB 순서로 변환
        print(f"조끼 픽셀: {img[140, 70]} > {rgb[140, 70]}")   # 같은 위치의 채널 순서 비교

    saved_path = os.path.join(_output, f"cam{camera}.png")   # 성공한 사진의 저장 경로 만들기
    saved = cv2.imwrite(saved_path, img)                        # 원본 BGR 이미지를 PNG로 저장
    if not saved:                                             # 저장에 실패했는지 확인
        print(f"{saved_path}: 저장 실패")                      # 저장 실패 메시지 출력
        continue                                              # 다시 읽는 단계는 건너뛰기

    back = cv2.imread(saved_path)                              # 저장한 PNG 파일을 다시 읽기
    same = back is not None and (back == img).all()             # 읽기 성공 여부와 모든 픽셀의 일치 확인
    print(f"{saved_path}: 원본과 같은가 {same}")                # 원본과 같으면 True 출력
    camera += 1                                               # 다음 저장 파일의 번호 증가
