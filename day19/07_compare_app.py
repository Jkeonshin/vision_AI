# 슬라이드 29. 종합 실습 - ② 밝기·대비 비교 화면 (학생용)
#
# ■ 문제  밝기와 대비를 조절해 원본과 나란히 비교하고, 야간 사진에 알맞은 설정값을 숫자로 찾는다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Row, gr.Slider 2개, gr.Image 2개, gr.Textbox
#   - button.click, release, 값을 돌려주는 초기화 버튼
#   - np.clip, mean, std, for문
#
# ■ 할 일
#   ① 대비를 곱하고 밝기를 더하는 함수 만들기
#   ② 평균 밝기, 밝기 차이(표준편차), 잘린 픽셀 비율을 설명으로 반환
#   ③ 원본과 결과를 나란히 놓고 슬라이더 두 개와 버튼 연결
#   ④ '처음 값으로' 버튼 : 밝기 0, 대비 1.0으로 되돌리고 결과 비우기
#   ⑤ 야간 사진에 설정 네 가지를 적용해 표로 출력
#   ⑥ 밝기만 더한 것과 대비를 곱한 것의 차이를 한 줄로 설명
#
# ■ 출력 예
#   밝기   0 대비 1.0: 평균 45, 밝기 차이 14, 잘린 값 0.0%
#   밝기  90 대비 1.0: 평균 135, 밝기 차이 14, 잘린 값 0.0%
#   밝기   0 대비 3.0: 평균 135, 밝기 차이 41, 잘린 값 0.5%
#   밝기  60 대비 4.0: 평균 226, 밝기 차이 37, 잘린 값 33.2%
#   정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 초기화 함수는 값만 돌려주면 된다 : return 0, 1.0, None, ''
#   • 잘린 픽셀 : 0 또는 255가 된 값의 비율
#   • 표준편차가 클수록 밝은 곳과 어두운 곳의 차이가 크다
#   • 슬라이더 범위 : 밝기 -100~100, 대비 0.5~4.0
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np
import gradio as gr

# 주어진 데이터 (야간 사진과 시험할 설정 : 밝기, 대비)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

settings = [(0, 1.0), (90, 1.0), (0, 3.0), (60, 4.0)]

# 여기에 코드를 작성하세요

def compare_photo(image, brightness, contrast):              # 밝기와 대비를 적용하고 결과를 설명하는 함수
    if image is None:                                        # 사진이 입력되었는지 확인
        return None, "사진을 먼저 올려 주세요"                  # 사진이 없으면 결과와 안내 문구를 반환
    original = image.astype(np.float32)                      # 계산 중 오버플로를 막기 위해 실수형으로 변환
    changed = original * contrast + brightness               # 대비를 곱한 뒤 밝기를 더함
    clipped = np.clip(changed, 0, 255)                       # 픽셀 값을 0부터 255 사이로 제한
    result = clipped.astype(np.uint8)                        # 화면에 보여 줄 이미지 자료형으로 변환
    clipped_pixels = ((changed <= 0) | (changed >= 255))     # 범위를 벗어나 잘린 픽셀을 표시
    clipped_ratio = clipped_pixels.mean() * 100              # 잘린 픽셀의 비율을 백분율로 계산
    message = (                                               # 화면에 표시할 통계 문장을 작성
        f"평균 {original.mean():.0f} → {result.mean():.0f}, "  # 보정 전후 평균 밝기를 표시
        f"밝기 차이 {result.std():.0f}, "                      # 결과 이미지의 표준편차를 표시
        f"잘린 값 {clipped_ratio:.1f}%"                       # 잘린 픽셀 비율을 표시
    )                                                        # 설명 문장 작성을 끝냄
    return result, message                                   # 보정 사진과 설명을 반환


def reset_controls():                                        # 처음 설정으로 되돌리는 함수
    return 0, 1.0, None, ""                                  # 밝기·대비와 결과·설명을 초기화


night_image = read_rgb("data/cctv_night.png")                # 시험할 야간 사진을 읽음
for test_brightness, test_contrast in settings:              # 네 가지 설정을 차례로 시험
    test_result, test_message = compare_photo(               # 현재 설정의 보정 결과를 계산
        night_image, test_brightness, test_contrast           # 야간 사진과 밝기·대비 값을 전달
    )                                                          # 시험용 함수 호출을 끝냄
    print(                                                     # 시험 설정과 통계 결과를 출력
        f"밝기 {test_brightness:3d} 대비 {test_contrast:.1f}: {test_message}"  # 한 설정의 결과를 한 줄로 표시
    )                                                          # 출력문을 끝냄
print("정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.")  # 밝기와 대비의 차이를 설명


with gr.Blocks() as demo:                                    # 비교 화면을 구성
    with gr.Row():                                            # 원본과 결과를 나란히 배치
        original_image = gr.Image(type="numpy", label="원본 사진")  # 입력 사진을 보여 줄 이미지 창
        result_image = gr.Image(type="numpy", label="보정 결과")     # 보정된 사진을 보여 줄 이미지 창
    brightness = gr.Slider(-100, 100, value=0, step=1, label="밝기")  # 더하거나 뺄 밝기 슬라이더
    contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")  # 곱할 대비 슬라이더
    apply_button = gr.Button("적용")                          # 보정 결과를 계산할 버튼
    explanation = gr.Textbox(label="설명")                    # 통계 설명을 보여 줄 텍스트 창
    reset_button = gr.Button("처음 값으로")                   # 설정과 결과를 초기화할 버튼
    apply_button.click(                                       # 적용 버튼을 눌렀을 때 함수 연결
        compare_photo,                                         # 실행할 사진 비교 함수
        inputs=[original_image, brightness, contrast],        # 사진과 두 조절값을 전달
        outputs=[result_image, explanation],                   # 결과 사진과 설명에 반환값을 표시
    )                                                         # 적용 버튼 연결을 끝냄
    brightness.release(                                       # 밝기 슬라이더에서 손을 뗄 때 함수 연결
        compare_photo,                                         # 실행할 사진 비교 함수
        inputs=[original_image, brightness, contrast],        # 사진과 두 조절값을 전달
        outputs=[result_image, explanation],                   # 결과 사진과 설명에 반환값을 표시
    )                                                         # 밝기 슬라이더 연결을 끝냄
    contrast.release(                                         # 대비 슬라이더에서 손을 뗄 때 함수 연결
        compare_photo,                                         # 실행할 사진 비교 함수
        inputs=[original_image, brightness, contrast],        # 사진과 두 조절값을 전달
        outputs=[result_image, explanation],                   # 결과 사진과 설명에 반환값을 표시
    )                                                         # 대비 슬라이더 연결을 끝냄
    reset_button.click(                                       # 초기화 버튼을 눌렀을 때 함수 연결
        reset_controls,                                        # 실행할 초기화 함수
        inputs=[],                                             # 초기화 함수에는 입력값이 필요 없음
        outputs=[brightness, contrast, result_image, explanation],  # 네 가지 화면 값을 초기화
    )                                                         # 초기화 버튼 연결을 끝냄


if __name__ == "__main__":                                  # 이 파일을 직접 실행할 때만 화면을 시작
    demo.launch()                                             # Gradio 앱을 로컬 주소로 실행
