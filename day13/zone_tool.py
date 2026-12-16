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
_output = _data / "zones" / _file.parent.name / _file.stem
_output.mkdir(parents=True, exist_ok=True)

# 기본 실행은 마우스로 선택한다. --demo는 교재 좌표로 재현한다.
import sys, csv, json
from pathlib import Path
import cv2

def select_zone(image):
    big = cv2.resize(image, None, fx=2, fy=2)
    x, y, w, h = cv2.selectROI("Select zone", big)
    cv2.destroyAllWindows()
    if w < 2 or h < 2:
        return None
    return [x//2, y//2, (x+w)//2, (y+h)//2]

def scale_box(box, base_size, image):
    # 가로와 세로가 다른 비율로 바뀔 수 있다.
    h, w = image.shape[:2]
    sx, sy = w/base_size[0], h/base_size[1]
    x1, y1, x2, y2 = box
    return [round(x1*sx), round(y1*sy), round(x2*sx), round(y2*sy)]

def main():
    day = cv2.imread(image_path("cctv_day.png"))
    night = cv2.imread(image_path("cctv_night.png"))
    if day is None or night is None:
        raise FileNotFoundError("주간·야간 사진 경로 확인")
    box = [180,130,310,225] if "--demo" in sys.argv else select_zone(day)
    if box is None:
        print("선택 취소")
        return
    folder = _output
    folder.mkdir(parents=True, exist_ok=True)
    config = {"camera":"camera01", "base_size":[day.shape[1],day.shape[0]],
              "zones":{"위험구역":box}}
    path = folder/"zone_config.json"
    path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    saved = json.loads(path.read_text(encoding="utf-8"))
    photos = {"day":day, "night":cv2.resize(night, (640,480))}
    with (folder/"zone_log.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["사진","크기","좌표","평균","표준편차","밝은 픽셀 비율(%)"])
        for name, image in photos.items():
            coords = scale_box(saved["zones"]["위험구역"], saved["base_size"], image)
            x1,y1,x2,y2 = coords
            crop = image[y1:y2,x1:x2]
            gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
            if not cv2.imwrite(str(folder/f"zone_{name}.png"), crop):
                raise OSError("이미지 저장 실패")
            row = [name, f"{image.shape[1]}×{image.shape[0]}", coords,
                   round(gray.mean().item(),1), round(gray.std().item(),1),
                   round((gray >= 200).mean().item()*100,1)]
            writer.writerow(row)
            print(*row)
    print("운영 메모 | 해상도와 설치 방향을 확인한다. 시점이나 각도가 바뀌면 구역을 다시 지정한다.")

if __name__ == "__main__":
    main()
