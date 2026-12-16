'''
while 반복문 기본 구조
while 조건:
    반복할 코드

1. count를 0부터 시작해 5번 "알림 #1" ~ "알림 #5" 출력 (반복할 때마다 count를 1씩 늘린다)
2. 누적 total이 100 이상이 될 때까지 25씩 더하며 "누적 0" 출력
3. sec = 3부터 1까지 "대피 초 전" 출력 후 "대피 시잱"

확인: count를 늘리는 줄을 빼면 어떻게 될까? (Ctrl+C로 멈춤)

'''

count = 0
while count < 5:
    print(f"알림 #{count + 1}")
    count += 1

# (2) 조건을 만족할 때까지 : 누적 100 이상이 될 때까지 25씩
total = 0
while total < 100:
    total += 25
    print(f"누적 {total}")

# (3) 카운트다운
sec = 3
while sec > 0:
    print(f"대피 {sec}초 전")
    sec -= 1
print("대피 시작")