# 슬라이드 23. 실습 - 관심 영역 표시 화면 만들기 (학생용)
#
# ■ 문제  좌표 네 개를 받아 사진에 구역을 그리고, 구역 안과 전체의 밝기를 비교해 보여 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Row, gr.Column, gr.Number(precision=0), gr.Markdown
#   - cv2.rectangle, 배열 자르기, copy
#   - if문, min, max, shape
#
# ■ 할 일
#   ① 좌표의 순서가 바뀌어 들어와도 작은 값이 x1, y1이 되게 정리
#   ② 사진 밖으로 나간 좌표는 사진 크기에 맞춰 자르기
#   ③ 구역의 넓이가 0이면 결과를 비우고 이유 반환
#   ④ 구역을 그린 사진, 잘라 낸 사진, 설명(크기와 밝기) 반환
#   ⑤ 왼쪽에 입력, 오른쪽에 결과를 놓고 버튼에 연결
#   ⑥ 정상, 순서 바뀜, 사진 밖, 넓이 0인 네 가지 좌표로 시험
#
# ■ 출력 예
#   정상: 구역 130x95, 구역 밝기 105 / 전체 137
#   순서 바뀜: 구역 130x95, 구역 밝기 105 / 전체 137
#   일부가 사진 밖: 구역 70x60, 구역 밝기 114 / 전체 137
#   모두 사진 밖: 구역이 사진(320x240) 안에 없습니다
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import gradio as gr

# 주어진 데이터 (작업장 사진과 시험할 좌표 x1, y1, x2, y2)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

tests = {"정상": (180, 130, 310, 225), "순서 바뀜": (310, 225, 180, 130),
         "일부가 사진 밖": (250, 180, 400, 300), "모두 사진 밖": (400, 300, 500, 400)}

# 여기에 코드를 작성하세요

def show_zone(image, x1, y1, x2, y2):                         # 사진에 구역을 표시하고 구역 정보를 반환
    if image is None:                                         # 사진이 입력되었는지 확인
        return None, None, "사진을 먼저 올려 주세요"             # 사진이 없으면 두 결과를 비우고 안내

    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)       # 화면에서 받은 좌표를 배열용 정수로 변환
    height, width = image.shape[:2]                           # 사진의 세로와 가로 크기를 확인
    left = min(x1, x2)                                        # 입력 순서와 관계없이 왼쪽 좌표를 선택
    right = max(x1, x2)                                       # 입력 순서와 관계없이 오른쪽 좌표를 선택
    top = min(y1, y2)                                         # 입력 순서와 관계없이 위쪽 좌표를 선택
    bottom = max(y1, y2)                                      # 입력 순서와 관계없이 아래쪽 좌표를 선택
    left = max(0, min(left, width))                           # 왼쪽 좌표를 사진 안의 범위로 제한
    right = max(0, min(right, width))                         # 오른쪽 좌표를 사진 안의 범위로 제한
    top = max(0, min(top, height))                            # 위쪽 좌표를 사진 안의 범위로 제한
    bottom = max(0, min(bottom, height))                      # 아래쪽 좌표를 사진 안의 범위로 제한

    if right <= left or bottom <= top:                        # 구역의 가로 또는 세로 넓이가 0인지 확인
        if left == width and right == width and top == height and bottom == height:  # 모두 사진 밖인지 확인
            reason = f"구역이 사진({width}x{height}) 안에 없습니다"  # 사진 밖 좌표에 대한 이유를 작성
        else:                                                  # 사진 안에서 넓이가 0인 경우
            reason = "구역의 넓이가 0입니다"                    # 넓이가 0인 이유를 작성
        return None, None, reason                              # 빈 결과 사진과 이유를 반환

    marked = image.copy()                                      # 원본 사진이 바뀌지 않도록 복사
    cv2.rectangle(marked, (left, top), (right, bottom), (255, 0, 0), 2)  # 복사본에 구역 테두리를 그림
    cropped = image[top:bottom, left:right]                    # y를 먼저 쓰고 x를 써서 구역을 잘라 냄
    zone_width = right - left                                  # 구역의 가로 길이를 계산
    zone_height = bottom - top                                 # 구역의 세로 길이를 계산
    zone_mean = cropped.mean()                                  # 구역 안의 평균 밝기를 계산
    whole_mean = image.mean()                                   # 전체 사진의 평균 밝기를 계산
    message = (                                                 # 구역 크기와 밝기 설명을 작성
        f"구역 {zone_width}x{zone_height}, "                   # 구역의 가로와 세로 크기를 표시
        f"구역 밝기 {zone_mean:.0f} / 전체 {whole_mean:.0f}"    # 구역과 전체의 평균 밝기를 표시
    )                                                          # 설명 문장 작성을 끝냄
    return marked, cropped, message                             # 표시 사진과 자른 사진과 설명을 반환


test_image = read_rgb("data/cctv_day.png")                    # 네 가지 좌표 시험에 사용할 사진을 읽음
for test_name, coordinates in tests.items():                   # 정상부터 사진 밖 좌표까지 차례로 시험
    test_marked, test_cropped, test_message = show_zone(        # 좌표별 구역 처리 결과를 계산
        test_image, *coordinates                                # 사진과 네 좌표를 함수에 전달
    )                                                           # 시험용 함수 호출을 끝냄
    print(f"{test_name}: {test_message}")                      # 시험 이름과 결과 설명을 출력


with gr.Blocks() as demo:                                      # 좌우로 나뉜 Gradio 화면을 구성
    with gr.Row():                                              # 입력 영역과 결과 영역을 한 줄에 배치
        with gr.Column():                                       # 왼쪽 입력 영역을 구성
            input_image = gr.Image(type="numpy", label="사진") # 분석할 사진 입력창
            x1 = gr.Number(label="x1", precision=0, value=0)   # 첫 번째 x 좌표 입력창
            y1 = gr.Number(label="y1", precision=0, value=0)   # 첫 번째 y 좌표 입력창
            x2 = gr.Number(label="x2", precision=0, value=100) # 두 번째 x 좌표 입력창
            y2 = gr.Number(label="y2", precision=0, value=100) # 두 번째 y 좌표 입력창
            run_button = gr.Button("구역 표시")                 # 구역 처리를 실행할 버튼
        with gr.Column():                                       # 오른쪽 결과 영역을 구성
            marked_image = gr.Image(type="numpy", label="구역 표시 사진")  # 테두리를 그린 사진 출력창
            cropped_image = gr.Image(type="numpy", label="잘라낸 구역")    # 구역만 자른 사진 출력창
            explanation = gr.Markdown()                         # 구역 크기와 밝기 설명 출력창
    run_button.click(                                           # 버튼을 눌렀을 때 함수 연결
        show_zone,                                               # 실행할 구역 처리 함수
        inputs=[input_image, x1, y1, x2, y2],                   # 사진과 네 좌표를 전달
        outputs=[marked_image, cropped_image, explanation],     # 세 결과 창에 반환값을 표시
    )                                                           # 버튼 이벤트 연결을 끝냄


if __name__ == "__main__":                                    # 이 파일을 직접 실행할 때만 화면을 시작
    demo.launch()                                               # Gradio 앱을 로컬 주소로 실행
