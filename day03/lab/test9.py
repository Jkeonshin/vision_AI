# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다



# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# (1) 이름 검증
name = input("이름: ").strip()
if not name:
    print("⚠️ 비어 있음")
#elif ____:
elif len(name) > 20:
    print(f"⚠️ 너무 김 ({len(name)}자)")
elif len(name) < 2:
    print("⚠️ 너무 짧음")
else:
    print(f"✓ '{name}' 등록 가능")

# (2) 카메라 ID 검증 : CAM 으로 시작하는가
cam = input("카메라 ID: ").strip().upper()
#if ____:
if cam[:3] == 'CAM':
    print(f"✓ {cam} 확인")
else:
    print("⚠️ CAM으로 시작해야 함")

# (3) 점수 범위 검증
score = int(input("점수 (0-100): "))
#if ____:
if 0 <= score <= 100:
    print("✓ 정상 범위")
else:
    print("⚠️ 범위 밖 입력")