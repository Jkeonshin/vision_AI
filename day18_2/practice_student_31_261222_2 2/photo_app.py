# 슬라이드 35. 종합 실습 - ⑤ 사진 분석 화면 (학생용)
#
# ■ 문제  사진을 올리고 밝기, 대비, 구역을 고르면 결과 사진과 설명이 나오는 화면을 설계안대로 완성한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - from photo_tools import ... (종합 실습 ①)
#   - gr.Blocks, Row, Column, Examples, Dropdown, Slider, Button
#   - click, release, change, cv2.imwrite, os.path.join
#
# ■ 할 일
#   ① photo_tools의 함수만 불러 쓰고, 이 파일에는 화면과 연결만 두기
#   ② analyze : 밝기 보정 → 구역 표시 → 설명 세 줄 반환
#   ③ 왼쪽에 사진·슬라이더 2개·구역·버튼, 오른쪽에 결과 사진·구역 사진·설명 배치
#   ④ 예시 사진 두 장(주간, 야간)을 눌러 바로 쓸 수 있게 하기
#   ⑤ 사진이 바뀌거나 지워지면 이전 결과 비우기
#   ⑥ '결과 저장' 버튼 : 결과 사진을 result.png로 저장, 결과가 없으면 이유 표시
#   ⑦ 설계안의 부품이 화면에 모두 있는지 하나씩 비교
#
# ■ 출력 예
#   [data/cctv_day.png / 밝기 0 / 대비 1.0]
#   사진 320x240, 평균 밝기 137 → 137
#   위험구역 130x95, 구역 밝기 105
#   밝기가 충분합니다
#   [data/cctv_night.png / 밝기 0 / 대비 1.0]
#   사진 320x240, 평균 밝기 45 → 45
#   위험구역 130x95, 구역 밝기 34
#   보기 어려운 어두운 사진입니다
#   [data/cctv_night.png / 밝기 20 / 대비 2.5]
#   사진 320x240, 평균 밝기 45 → 132
#   위험구역 130x95, 구역 밝기 106
#   밝기가 충분합니다
#   사진 없음: 사진을 먼저 올려 주세요
#   저장할 결과가 없습니다. 먼저 분석해 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 구역은 원본 좌표로 자르고, 밝기는 보정한 사진에서 잰다
#   • gr.Examples([[경로], [경로]], inputs=photo)
#   • 저장 전에 RGB를 BGR로 : cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
#   • photo.change(비우는 함수, None, 출력 목록)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import cv2
import gradio as gr

# 주어진 데이터 (예시 사진, 구역 설정 파일, 저장 폴더)
SAMPLES = ["data/cctv_day.png", "data/cctv_night.png"]
CONFIG = "data/zone_config.json"
FOLDER = os.path.join("safety_note", "day18")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요
