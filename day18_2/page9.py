# practice_student/01_zone_page.py 파일의 '할 일'을 순서대로 푸는 코드를 '여기에 코드를 작성하세요' 아래에 작성해 줘.
# 입력 설명: zone_config.json의 zones는 구역 이름 → [x1, y1, x2, y2]이다.
# 조건 1. 다음만 사용해: json.load, 딕셔너리 items, for문 / f-문자열, 문자열 더하기, 파일 쓰기 / h1, img, table, tr, th, td
# 조건 2. 이 밖의 라이브러리는 쓰지 마. 주어진 데이터 부분은 고치지 마.
# 조건 3. 시험 출력은 파일의 '출력 예'와 같은 모양으로 해 줘.
# 조건 4. 주석은 달지 마. 주석은 내가 직접 단다.

import json
# 주어진 데이터 (구역 설정 파일)
with open("data/zone_config.json", encoding="utf-8") as f:
    config = json.load(f)
html = """<!DOCTYPE html>
<html lang="ko">
<head><meta charset="utf-8"><title>구역 안내</title></head>
<body>
"""
html += f"<h1>{config['camera']} 구역 안내</h1>\n"                 # 카메라 이름을 제목에
html += '<img src="data/cctv_day.png" alt="작업장 사진" width="480">\n'
html += "<table border='1'>\n<tr><th>구역</th><th>왼쪽 위</th><th>오른쪽 아래</th><th>크기</th></tr>\n"
for name, (x1, y1, x2, y2) in config["zones"].items():          # 구역마다 표 한 줄
    size = f"{x2 - x1}x{y2 - y1}"
    html += f"<tr><td>{name}</td><td>({x1}, {y1})</td><td>({x2}, {y2})</td><td>{size}</td></tr>\n"
    print(name, (x1, y1), (x2, y2), size)
html += "</table>\n</body>\n</html>\n"
with open("zone_page.html", "w", encoding="utf-8") as f:
    f.write(html)
for tag in ["h1", "tr", "td"]:                                  # 여닫는 수 비교
    print(tag, "여는 태그", html.count(f"<{tag}>"), "/ 닫는 태그", html.count(f"</{tag}>"))
print("사진:", html.count("<img"), "개 / 저장: zone_page.html")