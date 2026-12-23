import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.request import urlopen
from urllib.error import HTTPError
 
address = ("127.0.0.1", 8018)                    # 내 컴퓨터, 8018번 문
server = HTTPServer(address, SimpleHTTPRequestHandler)               # 이 폴더의 파일을 보내 주는 서버
threading.Thread(target=server.serve_forever, daemon=True).start()   # 뒤에서 요청을 기다린다
 
for path in ["07_page.html", "data/cctv_day.png", "none.html"]:
    try:
        reply = urlopen("http://127.0.0.1:8018/" + path)             # 요청 보내기
        body = reply.read()                                          # 응답 내용
        print(path, "→", reply.status, reply.headers["Content-Type"], len(body), "바이트")
    except HTTPError as e:                                           # 없는 파일이면
        print(path, "→", e.code, "찾을 수 없음")
server.shutdown()                                # 서버 끄기