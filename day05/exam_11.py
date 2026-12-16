# 슬라이드 26. 실습 - (x, y) ROI 4꼭짓점 다루기 
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① ROI 네 꼭짓점을 (x, y) 튜플로 만든다 (왼쪽 위는 (100, 100))
#   ② 폭 = 오른쪽 위 x - 왼쪽 위 x, 높이 = 왼쪽 아래 y - 왼쪽 위 y
#   ③ 꼭짓점 4개를 리스트로 묶어 하나씩 출력
#   ④ 튜플은 고칠 수 없으니 왼쪽 위를 (0, 100)으로 새로 만든다
#
#   확인: 폭 200, 높이 150

# ① ROI 네 꼭짓점을 (x, y) 튜플로 만든다 (왼쪽 위는 (100, 100))

top_left = (100, 100)
top_right = (300, 100)
bottom_left = (100, 250)
bottom_right = (300, 250)
print(top_left, top_right, bottom_left, bottom_right)

width = top_right[0] - top_left[0]
height = bottom_left[1] - top_left[1]
print(f"폭: {width}, 높이: {height}")

# (2) 꼭짓점 4개를 리스트로 묶기
corners = [top_left, top_right, bottom_right, bottom_left]
for c in corners:
    print(c)

# (3) 튜플은 못 바꾼다 → 새 튜플을 만든다
# top_left[0] = 0          # 주석을 풀면 TypeError
top_left = (0, 100)
print("새 왼쪽 위:", top_left)