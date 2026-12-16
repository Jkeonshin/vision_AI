'''
# 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

allowed = ["김안전", "이작업", "박관리"]
restricted = ["A동 옥상", "고압설비실"]

name = input("이름: ").strip()
zone = input("구역: ").strip()

# (1)(2) 명단과 구역 검사
if name ____ allowed:
    print("✗ 미등록 작업자")
elif zone ____ restricted:
    print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
else:
    print(f"✓ {name}님 {zone} 진입 허용")

# (3) 위반 키워드 탐지
memo = input("현장 메모: ")
if ____ or "누출" in memo:
    print("🚨 긴급 키워드 감지")
'''



# 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

allowed = ["김안전", "이작업", "박관리"]
restricted = ["A동 옥상", "고압설비실"]

name = input("이름: ").strip()
zone = input("구역: ").strip()

# (1)(2) 명단과 구역 검사
if name not in allowed:
    print("✗ 미등록 작업자")
elif zone in restricted:
    print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
else:
    print(f"✓ {name}님 {zone} 진입 허용")

# (3) 위반 키워드 탐지
memo = input("현장 메모: ")
if "충돌" in memo or "누출" in memo:
    print("🚨 긴급 키워드 감지")