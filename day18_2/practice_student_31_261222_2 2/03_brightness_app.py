# 슬라이드 20. 실습 - 밝기 보정 화면 만들기 (학생용)
#
# ■ 문제  사진과 밝기 값을 받아 결과 사진과 설명을 보여 주고, 너무 밝아져 하얗게 된 픽셀이 얼마나 되는지 알린다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Blocks, gr.Image, gr.Slider, gr.Button, gr.Textbox
#   - button.click, slider.release
#   - astype, np.clip, mean, None 확인
#
# ■ 할 일
#   ① 밝기를 더하는 함수 : 결과 사진과 설명 글을 함께 반환
#   ② 설명에 평균 밝기 변화와 하얗게 된 픽셀의 비율(%) 넣기
#   ③ 사진이 없으면 결과를 비우고 안내 문구 반환
#   ④ 사진, 슬라이더, 버튼, 결과 사진, 설명을 배치하고 버튼과 슬라이더에 함수 연결
#   ⑤ 화면을 켜기 전에 주간·야간 사진으로 함수부터 시험
#
# ■ 출력 예
#   data/cctv_night.png +60: 평균 밝기 45 → 105, 하얗게 된 픽셀 0.0%
#   data/cctv_day.png +60: 평균 밝기 137 → 194, 하얗게 된 픽셀 3.9%
#   data/cctv_day.png +100: 평균 밝기 137 → 229, 하얗게 된 픽셀 24.4%
#   사진 없음: (None, '사진을 먼저 올려 주세요')
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np
import gradio as gr

# 주어진 데이터 (작업장 사진과 시험할 밝기 값)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)


tests = [("data/cctv_night.png", 60), ("data/cctv_day.png", 60), ("data/cctv_day.png", 100)]

# 여기에 코드를 작성하세요

def brighten(image, amount):  # 사진에 밝기 값을 더하고 결과 사진과 설명을 반환한다.
    if image is None:  # 사진이 선택되지 않았는지 확인한다.
        return None, "사진을 먼저 올려 주세요"  # 사진이 없으면 결과를 비우고 안내 문구를 반환한다.
    before = image.mean()  # 보정 전 사진의 평균 밝기를 계산한다.
    adjusted = np.clip(image.astype(np.int16) + int(amount), 0, 255).astype(np.uint8)  # 밝기를 더한 뒤 픽셀 범위를 0부터 255로 제한한다.
    after = adjusted.mean()  # 보정 후 사진의 평균 밝기를 계산한다.
    white_ratio = np.all(adjusted >= 255, axis=2).mean() * 100  # 모든 색상 채널이 흰색인 픽셀의 비율을 계산한다.
    description = f"평균 밝기 {before:.0f} → {after:.0f}, 하얗게 된 픽셀 {white_ratio:.1f}%"  # 계산 결과를 설명 문장으로 만든다.
    return adjusted, description  # 보정 사진과 설명을 함께 반환한다.

for path, amount in tests:  # 주간·야간 시험 사진과 밝기 값을 하나씩 확인한다.
    image = read_rgb(path)  # 시험할 사진을 RGB 배열로 읽는다.
    result, description = brighten(image, amount)  # 밝기 보정 함수를 실행한다.
    print(f"{path} +{amount}: {description}")  # 시험 사진별 보정 결과를 출력한다.
print("사진 없음:", brighten(None, 60))  # 사진이 없는 경우의 반환값을 확인한다.

with gr.Blocks(title="밝기 보정") as demo:  # 밝기 보정 화면을 만든다.
    with gr.Row():  # 입력 영역과 결과 영역을 한 줄에 배치한다.
        input_image = gr.Image(label="사진", type="numpy")  # 밝기를 보정할 사진 입력 칸을 만든다.
        result_image = gr.Image(label="결과 사진", type="numpy")  # 보정된 사진을 보여 줄 결과 칸을 만든다.
    brightness = gr.Slider(-100, 100, value=0, step=1, label="밝기")  # -100부터 100까지 밝기 슬라이더를 만든다.
    apply_button = gr.Button("밝기 보정")  # 밝기 보정 실행 버튼을 만든다.
    description_box = gr.Textbox(label="설명")  # 평균 밝기와 하얀 픽셀 비율을 보여 줄 설명 칸을 만든다.
    apply_button.click(brighten, inputs=[input_image, brightness], outputs=[result_image, description_box])  # 버튼을 누르면 보정 함수를 실행한다.
    brightness.release(brighten, inputs=[input_image, brightness], outputs=[result_image, description_box])  # 슬라이더를 놓아도 보정 함수를 실행한다.

demo.launch()  # Gradio 화면을 로컬 주소로 실행한다.
