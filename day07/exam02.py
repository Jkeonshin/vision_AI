# (1) 계산해서 출력
def calc_risk(base, violations, factor):
    score = (base + violations * 10) * factor
    print(f"최종 위험 점수: {score}")

calc_risk(20, 2, 1.5)

# (2) 계산 과정까지 출력
def calc_risk_detail(base, violations, factor):
    penalty = violations * 10
    before = base + penalty
    final = before * factor
    print(f"기본 점수: {base}")
    print(f"PPE 위반: {violations}건 × 10점 = {penalty}")
    print(f"가중 전 점수: {base} + {penalty} = {before}")
    print(f"최종 위험 점수: {before} × {factor} = {final}")

calc_risk_detail(20, 2, 1.5)

# (3) 보호구별 점수 : 헬멧 30, 조끼 20, 마스크 10 (미착용일 때)
def ppe_penalty(helmet, vest, mask):
    total = 0
    if not helmet:
        total += 30
    if not vest:
        total += 20
    if not mask:
        total += 10
    print(f"보호구 위반 점수: {total}점")

ppe_penalty(True, False, False)