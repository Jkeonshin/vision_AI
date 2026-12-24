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

def add_brightness(image, amount):                         # 사진에 슬라이더 값만큼 밝기를 더하는 함수
    if image is None:                                      # 사진을 선택하지 않았는지 확인
        return None, "사진을 먼저 올려 주세요"                  # 결과 사진을 비우고 안내 문구를 반환

    original = image.astype(np.float32)                    # 계산 중 값이 넘치지 않도록 실수형으로 변환
    changed = original + amount                            # 모든 픽셀에 밝기 값을 더함
    result = np.clip(changed, 0, 255).astype(np.uint8)      # 픽셀 범위를 0~255로 제한하고 이미지형으로 변환
    white_pixels = result.mean(axis=2) >= 255               # 결과 픽셀의 평균 밝기가 255인 픽셀을 표시
    white_ratio = white_pixels.mean() * 100                # 하얗게 된 픽셀의 비율을 백분율로 계산
    before_mean = original.mean()                           # 보정 전 전체 픽셀의 평균 밝기를 계산
    after_mean = result.mean()                              # 보정 후 전체 픽셀의 평균 밝기를 계산
    message = (                                             # 화면에 보여 줄 설명 문장을 만듦
        f"평균 밝기 {before_mean:.0f} → {after_mean:.0f}, "  # 평균 밝기 변화를 문장에 넣음
        f"하얗게 된 픽셀 {white_ratio:.1f}%"                 # 하얗게 된 픽셀 비율을 문장에 넣음
    )                                                       # 설명 문장 만들기를 끝냄
    return result, message                                  # 보정 사진과 설명을 함께 반환


for test_path, test_amount in tests:                       # 주간·야간 사진으로 함수를 먼저 시험
    test_image = read_rgb(test_path)                        # 시험할 사진을 RGB 배열로 읽음
    test_result, test_message = add_brightness(test_image, test_amount)  # 밝기 보정 결과를 계산
    print(f"{test_path} +{test_amount}: {test_message}")    # 시험 결과를 터미널에 출력


with gr.Blocks() as demo:                                  # Gradio 화면을 구성
    input_image = gr.Image(type="numpy", label="사진")    # 사용자가 올릴 RGB 사진 입력창
    brightness = gr.Slider(0, 100, value=0, step=1, label="밝기")  # 더할 밝기 값을 정하는 슬라이더
    apply_button = gr.Button("밝기 보정")                  # 밝기 보정을 실행할 버튼
    output_image = gr.Image(type="numpy", label="결과 사진")  # 보정된 사진을 보여 줄 출력창
    explanation = gr.Textbox(label="설명")                  # 평균 밝기와 하얀 픽셀 비율을 보여 줄 창
    apply_button.click(                                     # 버튼을 눌렀을 때 함수를 연결
        add_brightness,                                     # 실행할 밝기 보정 함수
        inputs=[input_image, brightness],                   # 함수에 전달할 사진과 밝기 값
        outputs=[output_image, explanation],                # 함수 결과를 표시할 두 출력창
    )                                                       # 버튼 이벤트 연결을 끝냄
    brightness.release(                                     # 슬라이더에서 손을 뗐을 때도 함수를 연결
        add_brightness,                                     # 실행할 밝기 보정 함수
        inputs=[input_image, brightness],                   # 함수에 전달할 사진과 밝기 값
        outputs=[output_image, explanation],                # 함수 결과를 표시할 두 출력창
    )                                                       # 슬라이더 이벤트 연결을 끝냄


if __name__ == "__main__":                                # 이 파일을 직접 실행했을 때만 화면을 시작
    demo.launch()                                           # Gradio 앱을 로컬 주소로 실행
