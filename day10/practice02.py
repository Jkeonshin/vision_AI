# 원본과 실습 결과를 분리한다. 어느 폴더에서 실행해도 같은 위치를 쓴다.
import os
from pathlib import Path
_file = Path(__file__).resolve()
_run = _file.parents[1] / "runs" / _file.parent.name / _file.stem
_run.mkdir(parents=True, exist_ok=True)
os.chdir(_run)

# 요청했던 것 : 위반 목록에서 시(hour)별 건수 {8: 2, 9: 1, ...}를 시 오름차순으로,
#              가장 많은 시와 건수를 (시, 건수)로, 위반이 없으면 (None, 0)
from itertools import count


def count_by_hour(violations):
    counts = {}
    for v in violations:
        # [버그 수정] 기존 코드: hour = v["시각"][:1]
        #  ① [:1]은 첫 글자 1개만 잘라서 "08:10" → "0", "10:30" → "1"이 됨
        #     → 08시와 09시가 "0"으로, 10시가 "1"로 섞여서 {'0': 3, '1': 3}이 나옴
        #  ② 잘라낸 값이 문자열이라 키가 "08"처럼 글자가 되어 숫자 키 {8: ...}와 같지 않음
        #  → 앞 두 글자 [:2]를 잘라 int()로 숫자로 바꿈 ("08" → 8, "10" → 10)
        hour = int(v["시각"][:2])
        counts[hour] = counts.get(hour, 0) + 1
    return dict(sorted(counts.items()))

def peak_hour(violations):
    counts = count_by_hour(violations)
    # [버그 수정] 위반이 없으면 counts가 빈 딕셔너리 {}가 됨
    #  → 빈 것에 max()를 쓰면 "ValueError: max() iterable argument is empty" 에러로 멈춤
    #  → max()를 부르기 전에 비어 있는지 먼저 확인하고, 비었으면 요청대로 (None, 0)을 돌려줌
    if not counts:
        return None, 0
    hour = max(counts, key=counts.get)
    return hour, counts[hour]

sample = [{"시각": "08:10"}, {"시각": "08:55"}, {"시각": "09:25"}, {"시각": "10:30"}, {"시각": "10:31"}, {"시각": "10:59"}]
print(count_by_hour(sample), peak_hour(sample))

# 여기에 assert 테스트를 4개 이상 쓰세요 (정상 · 경계 · 엣지)
assert count_by_hour(sample) == {8:2, 9:1, 10:3}
sample2 = [{"시각": "10:00"}, {"시각": "09:00"}]
assert list(count_by_hour(sample2)) == [9,10]
assert peak_hour(sample) == (10, 3)
sample3 = []
assert peak_hour(sample3) == (None, 0)

print("테스트 통과")

# # assert 개념
# def add(a, b):
#   return a + b

# assert add(1, 2) == 3
# print("테스트 통과")

# score = 85
# assert score < 50, "점수가 높다"