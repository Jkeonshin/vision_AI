# 보고서 형태로 오늘의 문서를 만드는 도구 - 수업에서 만들어 둔 파일이다. AUTHOR에 이름만 적고 나머지는 고치지 않는다.
import os, json, datetime
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs

AUTHOR = "이름을 적으세요"
DAY, TITLE = "day21", "AI 관제 운영안"
SECTIONS = {                                           # 절 번호 : (제목, 이 절을 채우는 실습)
    1: ("다른 회사의 도입 사례", "실습 2"),
    2: ("우리 관제 구성도", "종합 실습 ④"),
    3: ("단계별 역할 분담", "실습 3, 종합 실습 ②"),
    4: ("경보 기준 시간", "실습 1, 종합 실습 ③"),
    5: ("경보 확인 시간 점검", "실습 4, 종합 실습 ①"),
    6: ("운영 전에 고칠 것", "종합 실습 ⑤"),
}
FOLDER = os.path.join("safety_note", DAY)
PARTS = os.path.join(FOLDER, "report_parts.json")      # 지금까지 넣은 절을 모아 두는 파일
REPORT = os.path.join(FOLDER, "report.html")           # 브라우저로 여는 문서
STYLE = """<style>body{font-family:'Malgun Gothic','Apple SD Gothic Neo','Noto Sans CJK KR',sans-serif;width:920px;margin:36px auto;color:#222;line-height:1.6}
h1{font-size:30px;margin:0 0 6px} h2{font-size:21px;margin:34px 0 10px;border-bottom:2px solid #5D77FB;padding-bottom:6px} .info{color:#666;margin-bottom:18px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0} th{background:#33395C;color:#fff;padding:7px;text-align:left} td{border:1px solid #ddd;padding:6px 7px}
.tag{font-size:13px;color:#fff;border-radius:4px;padding:2px 9px;margin-left:8px;vertical-align:middle} .me{background:#EEF1FF;border-radius:6px;padding:11px 15px;margin:12px 0} .none{color:#999}
@media print{h2{break-after:avoid} table,.me{break-inside:avoid}}</style>"""
COLOR = {"확정": "#2B7A3D", "초안": "#E08600", "작성 전": "#ADB5BD"}


def add_section(no, stage, table=None, fig=None, opinion=""):
    os.makedirs(FOLDER, exist_ok=True)
    parts = json.load(open(PARTS, encoding="utf-8")) if os.path.exists(PARTS) else {}
    if stage == "초안" and parts.get(str(no), {}).get("stage") == "확정":
        return                                         # 확정한 절은 초안으로 되돌리지 않는다
    part = {"stage": stage, "opinion": opinion, "table": "", "fig": ""}
    if table is not None:
        part["table"] = table.to_html(index=False, na_rep="-", border=0)
    if fig is not None:
        copy = go.Figure(fig)                          # 원래 그림은 그대로 두고 문서 너비에 맞춘 사본을 넣는다
        copy.update_layout(width=min(fig.layout.width or 900, 900))
        part["fig"] = copy.to_html(full_html=False, include_plotlyjs=False)
    parts[str(no)] = part
    with open(PARTS, "w", encoding="utf-8") as f:
        json.dump(parts, f, ensure_ascii=False)
    write_report(parts)


def write_report(parts):
    def tag(no):
        stage = parts.get(str(no), {}).get("stage", "작성 전")
        return f'<span class="tag" style="background:{COLOR[stage]}">{stage}</span>'
    done = len([p for p in parts.values() if p["stage"] == "확정"])
    page = f'<h1>{TITLE}</h1><div class="info">작성자 {AUTHOR} · 작성일 {datetime.date.today()} · 확정 {done} / {len(SECTIONS)}절</div>'
    page += "<table><tr><th>절</th><th>제목</th><th>상태</th></tr>"
    page += "".join([f"<tr><td>{no}</td><td>{name}</td><td>{tag(no)}</td></tr>" for no, (name, who) in SECTIONS.items()]) + "</table>"
    for no, (name, who) in SECTIONS.items():
        page += f"<h2>{no}. {name}{tag(no)}</h2>"
        part = parts.get(str(no))
        if part is None:
            page += f'<p class="none">아직 비어 있다 - {who}에서 채운다</p>'
        else:
            page += f'<div class="me"><b>내 판단</b> {part["opinion"] or "아직 적지 않았다"}</div>{part["table"]}{part["fig"]}'
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write(f'<html><head><meta charset="utf-8"><title>{TITLE}</title>{STYLE}<script>{get_plotlyjs()}</script></head><body>{page}</body></html>')
