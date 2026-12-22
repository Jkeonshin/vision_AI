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
workers = [("김안전", "CAM01", True, True, True, 20, 1.0),
           ("이작업", "CAM03", False, True, False, 40, 1.5),
           ("박관리", "CAM02", True, False, True, 30, 1.2)]


def check_ppe(helmet, vest, mask):                  # ① 보호구를 각각 검사합니다.
    missing = []                                    # 미착용한 보호구 이름을 모읍니다.
    if not helmet:                                  # 헬멧을 쓰지 않았다면
        missing.append("헬멧")                      # 목록에 헬멧을 추가합니다.
    if not vest:                                    # 조끼를 입지 않았다면
        missing.append("조끼")                      # 목록에 조끼를 추가합니다.
    if not mask:                                    # 마스크를 쓰지 않았다면
        missing.append("마스크")                    # 목록에 마스크를 추가합니다.
    return len(missing), missing                    # 점수 계산용 개수와 알림용 목록을 반환합니다.


def calc_risk(base, missing_count, factor=1.0):      # ② 가중치를 생략하면 1.0을 사용합니다.
    return (base + missing_count * 15) * factor     # 미착용 한 개당 15점을 더한 뒤 가중치를 곱합니다.


def get_grade(score):                               # ③ 높은 점수부터 확인합니다.
    if score >= 90:
        return "매우위험"                           # 90점 이상
    elif score >= 70:
        return "위험"                               # 70점 이상 90점 미만
    elif score >= 50:
        return "주의"                               # 50점 이상 70점 미만
    return "정상"                                   # 50점 미만


def make_alert(name, camera, score, grade, missing):  # ④ 알림 한 줄을 만듭니다.
    items = ", ".join(missing) if missing else "없음"  # 목록이 비었으면 '없음'으로 표시합니다.
    return f"[{grade}] {name} @ {camera} | {score:.0f}점 | 미착용: {items}"  # 소수점 없이 표시합니다.


if __name__ == "__main__":
    for name, camera, h, v, m, base, factor in workers:  # 작업자 한 명의 정보 7개를 꺼냅니다.
        count, missing = check_ppe(h, v, m)             # 미착용 개수와 목록을 나누어 받습니다.
        score = calc_risk(base, count, factor)          # 개수로 위험 점수를 계산합니다.
        grade = get_grade(score)                        # 점수에 맞는 등급을 구합니다.
        print(make_alert(name, camera, score, grade, missing))  # 완성된 알림만 출력합니다.
