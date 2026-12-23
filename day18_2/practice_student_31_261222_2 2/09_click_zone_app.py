# 슬라이드 33. 종합 실습 - ④ 사진을 눌러 구역 만들기 (선택) (학생용)
#
# ■ 문제  사진을 누른 자리를 꼭짓점으로 모아 다각형 구역을 그리고, 설정 파일로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - photo.select, gr.SelectData의 evt.index
#   - gr.State로 점 기억하기, 리스트
#   - cv2.polylines, cv2.circle, json.dump
#
# ■ 할 일
#   ① add_point(points, x, y) : 점을 더한 새 리스트 반환
#   ② draw(image, points) : 점과 선을 그리고, 세 개 이상이면 닫힌 다각형으로 표시
#   ③ 사진을 누르면 점이 추가되고 개수와 좌표가 표시되게 연결
#   ④ '마지막 점 지우기'와 '저장' 버튼 추가
#   ⑤ 점이 세 개보다 적으면 저장하지 않고 이유 표시
#   ⑥ 점 다섯 개를 차례로 넣어 화면 없이 시험
#
# ■ 출력 예
#   점이 2개라 저장하지 않았습니다. 세 개 이상 눌러 주세요
#   점 5개: [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]
#   하나 지움: 점 4개: [[180, 130], [290, 130], [310, 150], [310, 225]]
#   저장: my_zone.json (점 5개)
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 이벤트 함수의 마지막 매개변수에 evt: gr.SelectData를 쓰면 누른 자리가 들어온다
#   • evt.index는 [x, y]
#   • gr.State([])는 화면에 보이지 않는 기억 칸
#   • 사진이 바뀌면 점도 비워야 한다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import os
import cv2
import numpy as np
import gradio as gr

# 주어진 데이터 (시험할 때 누른 자리 다섯 곳)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

clicks = [(180, 130), (290, 130), (310, 150), (310, 225), (180, 225)]
FOLDER = os.path.join("safety_note", "day18")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요
