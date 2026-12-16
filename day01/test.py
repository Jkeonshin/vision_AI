# 입력은 문자열이다. 계산할 때만 정수로 변환한다.
worker_name = input("작업자 이름: ").strip()
age_text = input("나이: ")
print(age_text, type(age_text))
worker_age = int(age_text)
print(worker_name, worker_age, type(worker_age))
