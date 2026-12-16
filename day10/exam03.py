# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 요구사항 : 신뢰도 0.7 이상만 알림, fire·smoke = critical / 나머지 warning,
#           표준 라이브러리만, timestamp는 ISO 형식, 필수 키가 없으면 None
# 5단계 : 시그니처 → 의존성 → 핵심 로직(경계값 0.7, 0.699) → 적합성(도메인) → 예외(엣지)
# 찾은 문제를 아래 주석에 적고, 수정 요청 4원칙으로 AI에게 요청한 뒤 고친다
"""
import pandas as pd

def make_alert(d: dict):
    if d["confidence"] > 0.7:
        return None
    levels = {"fire": "critical"}
    return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
            "level": levels.get(d["label"], "warning"),
            "timestamp": datetime.now().isoformat(timespec="seconds")}
"""
# 찾은 문제 :
# 1) import pandas (허용 하지 않는 외부 라이브러리), 사용하지도 않음
# 2) 0.7 이상일때 return None => 반전시켜야함
# 3) import datetime이 없음
# 4) {"fire": "critical", "smoke": "critital"} smoke가 빠짐
# 5) label값이 없는 입력 미처리

#수정코드
from datetime import datetime

def make_alert(d: dict):
    if "label" not in d or "confidence" not in d:
      return None
    if d["confidence"] < 0.7:
        return None
    levels = {"fire": "critical", "smoke": "critical"}
    return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
            "level": levels.get(d["label"], "warning"),
            "timestamp": datetime.now().isoformat(timespec="seconds")}

# 테스트 : 고친 뒤 아래 결과가 요구사항과 맞는지 확인
tests = [{"label": "fire", "confidence": 0.7}, {"label": "fire", "confidence": 0.699},
         {"label": "smoke", "confidence": 0.9}, {"label": "person", "confidence": 0.95},
         {"confidence": 0.9}]

for t in tests:
  a = make_alert(t)
  print(a)


