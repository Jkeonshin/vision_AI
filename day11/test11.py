# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 목표: 숫자로 CCTV 화면을 그리고, 위험구역에서 작업자를 판정한 뒤 이미지와 운영 메모를 남긴다.
import os  # 저장 폴더를 만들고 파일 경로를 잇으려고 가져온다
import numpy as np  # 화면 배열을 만들고 위험구역을 자르려고 가져온다
import matplotlib.pyplot as plt  # 배열을 흑백 PNG로 저장하려고 가져온다

LIMIT = 230  # 이 밝기 이상이면 작업자로 본다. 작업자 밝기 240에 맞춘 기준이다
DANGER_TOP = 40  # 위험구역은 40행부터다
DANGER_BOTTOM = 58  # 57행까지라 끝은 58 앞에서 자른다
DANGER_LEFT = 50  # 위험구역은 50열부터다
DANGER_RIGHT = 78  # 77열까지라 끝은 78 앞에서 자른다


def paint_frame():
    np.random.seed(42)  # 바닥 밝기가 실행할 때마다 같게 나오게 씨앗을 고정한다
    frame = np.random.randint(95, 106, size=(60, 80), dtype=np.uint8)  # 95 이상 106 미만으로 바닥을 깐다
    frame[25:35, :] = 160  # 25~34행 전체를 작업 통로 밝기 160으로 칠한다
    frame[DANGER_TOP:DANGER_BOTTOM, DANGER_LEFT:DANGER_RIGHT] = 60  # 위험구역을 통로보다 어두운 60으로 칠한다
    frame[27:33, 10:14] = 240  # 통로 위 작업자 1을 240으로 올린다
    frame[44:50, 60:64] = 240  # 위험구역 안 작업자 2는 구역을 칠한 뒤에 올려야 덮이지 않는다
    return frame  # 칠하기가 끝난 원본 화면을 돌려준다


def copy_danger(frame):
    roi = frame[DANGER_TOP:DANGER_BOTTOM, DANGER_LEFT:DANGER_RIGHT]  # 위험구역은 18행 28열이다
    return roi.copy()  # 잘라 고칠 때 원본 화면이 따라 바뀌지 않게 복사한다


def judge_worker(roi, limit):
    brightest = int(roi.max())  # 위험구역에서 가장 밝은 칸을 기준으로 삼는다
    if brightest >= limit:  # 작업자 밝기 240은 기준 230을 넘는다
        verdict = "위험구역 안 작업자 감지"  # 기준 이상이면 사람이 있는 것으로 본다
    else:  # 바닥이나 위험구역 색만 있으면 기준에 못 미친다
        verdict = "위험구역 안 작업자 없음"  # 기준 미만이면 감지로 보지 않는다
    return brightest, verdict  # 최대 밝기와 판정 문장을 함께 돌려준다


def mark_danger(frame):
    marked = frame.copy()  # 테두리는 표시본에만 그려 원본 기록을 남긴다
    marked[DANGER_TOP, DANGER_LEFT:DANGER_RIGHT] = 255  # 위험구역 위 변을 흰색으로 표시한다
    marked[DANGER_BOTTOM - 1, DANGER_LEFT:DANGER_RIGHT] = 255  # 아래 변은 끝 행 바로 앞 칸이다
    marked[DANGER_TOP:DANGER_BOTTOM, DANGER_LEFT] = 255  # 왼쪽 변을 흰색으로 표시한다
    marked[DANGER_TOP:DANGER_BOTTOM, DANGER_RIGHT - 1] = 255  # 오른쪽 변은 끝 열 바로 앞 칸이다
    return marked  # 테두리가 칠해진 표시본을 돌려준다


def save_views(folder, frame, marked, roi):
    os.makedirs(folder, exist_ok=True)  # 운영 노트 폴더가 없으면 만들고, 있으면 그대로 쓴다
    script_dir = os.path.dirname(os.path.dirname(folder))  # safety_note의 상위가 test11.py가 있는 폴더다
    images = [("frame.png", frame), ("frame_marked.png", marked), ("danger_roi.png", roi)]  # 저장할 세 장의 이름과 배열이다
    for name, image in images:  # 원본, 표시본, 위험구역을 같은 방식으로 남긴다
        plt.imsave(os.path.join(folder, name), image, cmap="gray", vmin=0, vmax=255)  # 운영 노트 폴더에 흑백 PNG로 저장한다
        plt.imsave(os.path.join(script_dir, name), image, cmap="gray", vmin=0, vmax=255)  # test11.py 옆에서도 바로 보이게 한 장 더 저장한다
    return sorted(os.listdir(folder))  # 저장된 파일 이름을 출력 예 순서로 돌려준다


def main():
    frame = paint_frame()  # 바닥, 통로, 위험구역, 작업자 순서로 화면을 칠한다
    height, width = frame.shape  # 배열은 세로가 먼저고, 말할 때는 가로를 먼저 말한다
    print(f"화면: 가로 {width} × 세로 {height}, {frame.dtype}, 칸 {frame.size}개")  # 크기, 자료형, 칸 수를 출력한다
    roi = copy_danger(frame)  # 위험구역만 복사해 판정에 쓴다
    brightest, verdict = judge_worker(roi, LIMIT)  # 가장 밝은 값이 기준 이상인지 판정한다
    print(f"위험구역: {roi.shape}, 가장 밝은 값 {brightest}, 기준 {LIMIT}")  # 자른 크기와 밝기, 기준을 출력한다
    print(f"판정: {verdict}")  # 작업자 감지 여부를 출력한다
    marked = mark_danger(frame)  # 원본은 두고 표시본에만 테두리를 그린다
    print(f"원본 테두리 자리: {frame[DANGER_TOP, DANGER_LEFT]} / 표시본: {marked[DANGER_TOP, DANGER_LEFT]}")  # 같은 칸이 60에서 255가 됐는지 본다
    folder = os.path.join("safety_note", "day11")  # 스크립트 옆 운영 노트 폴더에 모은다
    names = save_views(folder, frame, marked, roi)  # 원본, 표시본, 위험구역 세 장을 저장한다
    print(f"저장: {names}")  # 저장된 파일 이름 목록을 출력한다
    print("[운영 메모] 기준 230은 작업자 밝기 240에 맞춘 값이다. 흰 안전모, 조명 반사도 230을 넘으면 작업자로 오인할 수 있다.")  # 기준을 둔 이유와 오인 가능성을 한 줄로 남긴다


if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 화면을 그리고 저장한다
    main()
