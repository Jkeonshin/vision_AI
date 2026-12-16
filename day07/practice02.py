# ■ 문제  작업자 3명의 보호구·기본 점수·가중치로 알림 문장을 만들어라.
# ■ 데이터  workers = [(이름, 카메라, 헬멧, 조끼, 마스크, 기본 점수, 가중치), ... 3명]
# ■ 만들 함수
#    ① check_ppe(helmet, vest, mask) → (미착용 개수, 미착용 이름 리스트)
#    ② calc_risk(base, missing_count, factor=1.0) → (기본 + 미착용 × 15) × 가중치
#    ③ get_grade(score) → 90↑ 매우위험 / 70↑ 위험 / 50↑ 주의 / 정상
#    ④ make_alert(name, camera, score, grade, missing) → 알림 문자열 반환
# ■ 출력 예
#    [정상] 김안전 @ CAM01 | 20점 | 미착용: 없음
#    [매우위험] 이작업 @ CAM03 | 105점 | 미착용: 헬멧, 마스크
#    [주의] 박관리 @ CAM02 | 54점 | 미착용: 조끼
#
# [힌트] 막히면 하나씩 보세요
#   • 함수 하나는 한 가지 일만, print는 마지막 한 곳
#   • 일곱 값을 한 번에 → for name, cam, h, v, m, base, factor in workers:
#   • 앞 함수의 결과를 다음 함수의 인수로 넘긴다
#   • 미착용 문장 → ", ".join(missing), 비었으면 "없음" (3일차 삼항)
#   • 점수는 {score:.0f}로 소수점 없이

# (이름, 카메라, 헬멧, 조끼, 마스크, 기본 점수, 시간대 가중치)
# 여기에 코드를 작성하세요
from tabnanny import check


def check_ppe(helmet, vest, mask):
    missing = []
    if not helmet:
        missing.append("헬멧")
    if not vest:
        missing.append("조끼")
    if not mask:
        missing.append("마스크")
    return len(missing), missing

def calc_risk(base, missing_count, factor=1.0):
    return (base + missing_count * 15) * factor

def get_grade(score):
    if score >= 90:
        return "매우위험"
    elif score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    else:
        return "정상"

def make_alert(n, c, s, g, m):
    #item = ", ".join(m) if m else "없음"
    return f"[{g}] {n} @ {c} | {s:.0f}점 | 미착용: {m}"

workers = [("김안전", "CAM01", True, True, True, 20, 1.0),
           ("이작업", "CAM03", False, True, False, 40, 1.5),
           ("박관리", "CAM02", True, False, True, 30, 1.2)]

for name, camera, h, v, m, base, factor in workers:
    count, missing = check_ppe(h, v, m)
    score = calc_risk(base, count, factor)
    grade = get_grade(score)
    print(make_alert(name, camera, score, grade, missing ))