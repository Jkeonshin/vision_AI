import cv2
import gradio as gr
# 주어진 데이터 (작업장 사진과 시험할 좌표 x1, y1, x2, y2)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
tests = {"정상": (180, 130, 310, 225), "순서 바뀜": (310, 225, 180, 130),
         "일부가 사진 밖": (250, 180, 400, 300), "모두 사진 밖": (400, 300, 500, 400)}

def show_zone(image, x1, y1, x2, y2):
    if image is None:
        return None, None, "사진을 먼저 올려 주세요"
    if None in (x1, y1, x2, y2):                       # 숫자 칸을 비운 경우
        return None, None, "좌표 네 개를 모두 적어 주세요"
    h, w = image.shape[:2]

    

    left, right = max(0, min(x1, x2)), min(w, max(x1, x2))     # 작은 값이 왼쪽
    top, bottom = max(0, min(y1, y2)), min(h, max(y1, y2))
    if left >= right or top >= bottom:
        return None, None, f"구역이 사진({w}x{h}) 안에 없습니다"
    view = image.copy()                                # 원본에는 그리지 않는다
    cv2.rectangle(view, (left, top), (right, bottom), (255, 0, 0), 2)
    part = image[top:bottom, left:right]
    text = f"구역 {right - left}x{bottom - top}, 구역 밝기 {part.mean():.0f} / 전체 {image.mean():.0f}"
    return view, part, text
with gr.Blocks(title="관심 영역") as demo:
    gr.Markdown("# 관심 영역 표시")
    with gr.Row():
        with gr.Column(scale=1):                       # 왼쪽 : 입력
            photo = gr.Image(label="사진")
            boxes = [gr.Number(value, label=name, precision=0)
                     for name, value in [("x1", 180), ("y1", 130), ("x2", 310), ("y2", 225)]]
            button = gr.Button("구역 표시", variant="primary")
        with gr.Column(scale=2):                       # 오른쪽 : 결과
            view, part = gr.Image(label="구역 표시"), gr.Image(label="구역만")
            message = gr.Textbox(label="설명")
    button.click(show_zone, [photo] + boxes, [view, part, message])
day = read_rgb("data/cctv_day.png")
for name, box in tests.items():
    print(f"{name}: {show_zone(day, *box)[2]}")
demo.launch()