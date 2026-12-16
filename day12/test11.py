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


# 야간 화면의 밝기를 보정하고 지정한 영역만 검사한다.
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

GAIN, THRESHOLD = 2.8, 200
ZONE = (130, 225, 180, 310)
folder = Path("safety_note/day12")
folder.mkdir(parents=True, exist_ok=True)

def save(name, array):
    # 모든 그림에서 검정과 흰색의 기준을 같게 고정한다.
    plt.imsave(folder / name, array, cmap="gray", vmin=0, vmax=255)

with Image.open(image_path("cctv_night.png")) as source:
    rgb = np.array(source.convert("RGB"))
gray = (rgb * [0.299, 0.587, 0.114]).sum(axis=2)
# 실수로 계산하고 범위를 제한한 뒤 정수로 바꿔 넘침을 막는다.
fixed = np.clip(gray * GAIN, 0, 255).astype(np.uint8)
mask = fixed >= THRESHOLD
y1, y2, x1, x2 = ZONE
inside = mask[y1:y2, x1:x2].sum()
print(f"원본 흑백 평균 {gray.mean():.1f} → 보정 후 {fixed.mean():.1f}")
print("밝은 픽셀", mask.sum(), "구역 안", inside, "구역 밖", mask.sum()-inside)
print("밝은 물체 감지" if inside >= 50 else "기준 미달")
line = np.full((len(gray), 4), 255, dtype=np.uint8)
save("night_fixed.png", fixed)
save("night_inverted.png", 255 - fixed)
save("bright_only.png", np.where(mask, fixed, 0))
save("compare.png", np.hstack([gray.astype(np.uint8), line, fixed]))
print("저장", sorted(p.name for p in folder.glob("*.png")))
print("운영 메모 | 창문과 통로의 반사광도 밝게 보인다. 밝기만으로 안전모를 확정할 수 없다.")
