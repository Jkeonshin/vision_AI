# (1) 한 줄 docstring
def is_dangerous(score):
    """점수가 70점 이상이면 True를 반환해준다"""
    return score >= 70

# (2) 여러 줄 docstring : Args / Returns
def calc_team_stats(scores):
    """팀 점수의 평균과 최고 점수를 계산한다.

    Args:
        scores: 점수 리스트
    Returns:
        (평균, 최고 점수) 튜플
    """
    return sum(scores) / len(scores), max(scores)

# (3) 확인
help(is_dangerous)
print(calc_team_stats.__doc__)
