# 입력 정규화 실습

# STEP 1. 이름 입력 - 앞뒤에 스페이스를 넣어서 입력해 보기
raw_name = input("이름 입력 (앞뒤에 스페이스 넣기): ")
clean_name = raw_name.strip()

print("=" * 30)
print("STEP 1. 이름 정규화")
print(f"원본: [{raw_name}]  길이: {len(raw_name)}")
print(f"strip 후: [{clean_name}]  길이: {len(clean_name)}")
print(f"원본 == '김안전' : {raw_name == '김안전'}")       # False
print(f"strip 후 == '김안전' : {clean_name == '김안전'}")  # True

# STEP 2. 카메라 ID 입력 - 대소문자 섞어서 입력해 보기 (예: " cAm01 ")
raw_cam = input("카메라 ID 입력: ")
clean_cam = raw_cam.strip().upper()

print("=" * 30)
print("STEP 2. 카메라 ID 정규화")
print(f"원본: [{raw_cam}]")
print(f"정규화: [{clean_cam}]")
print(f"원본 == 'CAM01' : {raw_cam == 'CAM01'}")       # False
print(f"정규화 == 'CAM01' : {clean_cam == 'CAM01'}")  # True

# STEP 3. y/n 입력 - Y, " y ", Yes, YES 모두 인식하기
raw_answer = input("작업을 시작할까요? (y/n): ")
answer = raw_answer.strip().lower()
is_yes = answer == "y" or answer == "yes"

print("=" * 30)
print("STEP 3. 예/아니오 정규화")
print(f"원본: [{raw_answer}] → 정규화: [{answer}]")
print(f"예로 인식: {is_yes}")
print("=" * 30)