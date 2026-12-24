# 슬라이드 31. 종합 실습 - ③ 구역을 골라 표시하는 화면 (학생용)
#
# ■ 문제  설정 파일의 구역을 목록에서 고르면 표시하고, 크기가 다른 사진에서도 같은 자리를 가리키게 한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Dropdown(choices, value), dropdown.change
#   - json.load, 딕셔너리, round
#   - cv2.rectangle, copy, 배열 자르기
#
# ■ 할 일
#   ① zone_config.json의 구역 이름으로 선택 목록 만들기
#   ② 사진 크기와 기준 크기(320x240)의 비율로 좌표 맞추기
#   ③ 사진의 가로세로 비율이 기준과 다르면 안내 문구 반환
#   ④ 구역을 그린 사진, 자른 사진, 설명 표시
#   ⑤ 목록을 바꾸거나 사진을 올리면 버튼 없이 바로 갱신
#   ⑥ 320과 640 사진의 구역이 같은 자리인지 사진 크기로 나눈 값으로 확인
#
# ■ 출력 예
#   구역: ['위험구역', '통로']
#   위험구역 (180, 130, 310, 225), 사진 320x240의 56.2%~96.9% 위치
#   통로 (0, 103, 170, 205), 사진 320x240의 0.0%~53.1% 위치
#   위험구역 (360, 260, 620, 450), 사진 640x480의 56.2%~96.9% 위치
#   통로 (0, 206, 340, 410), 사진 640x480의 0.0%~53.1% 위치
#   기준(320x240)과 가로세로 비율이 다른 사진입니다: 320x180
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 목록의 처음 값 : value=names[0]
#   • 사진이 바뀌는 순간 : photo.change(...)
#   • 가로 배수와 세로 배수가 다르면 비율이 다른 사진이다
#   • 구역을 추가할 때 코드가 아니라 설정 파일만 고치면 되는지 확인
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import cv2
import gradio as gr

# 주어진 데이터 (구역 설정 파일과 크기가 다른 사진)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

with open("data/zone_config.json", encoding="utf-8") as f:
    config = json.load(f)
zones, (base_w, base_h) = config["zones"], config["base_size"]
photos = ["data/cctv_night.png", "data/cctv_night_640.png"]

# 여기에 코드를 작성하세요
