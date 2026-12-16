THRESHOLD = 70

# (1) 지역 변수는 함수 안에서만
def judge(score):
    inside = score >= THRESHOLD
    return inside

print(judge(80))
# print(inside)                 # 주석을 풀면 NameError

# (2) global 없이 바꾸려 하면? → 함수 안에 새 지역 변수가 생길 뿐
count = 0
def add_wrong():
    count = 100
add_wrong()
print(f"global 없이: {count}")

# (3) global로 바꾸기 (권장하지 않음)
def add_global():
    global count
    count += 1
add_global()
print(f"global 사용: {count}")

# (4) 권장 : 값을 받아서 돌려준다
def add_return(c):
    return c + 1
count = add_return(count)
print(f"return 사용: {count}")