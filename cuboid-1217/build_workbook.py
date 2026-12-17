"""워크북: 직육면체 단원평가 오답 7문제의 개념을 7차시로 쉽게 익힌다(차시마다 개념 쪽 + 연습 쪽).

python3 build_workbook.py  ->  workbook.html
node ../render_pdf.js workbook.html workbook.pdf
"""

from common import X, EQ, P, M, BASE_CSS, TYPES, PROBS, SEEN, CUBOID, perp_text, face_name, choice_box, two, string_len, check
from figs import (cuboid, giftbox, net13, net16, netB, netC, cube_cross, vert3, _line, FACES, perpendicular, RED, G)

BLUE = "#24548a"


# ---------- 블록 ----------
def stages(*items):
    return '<div class="stages">' + '<div class="arr">→</div>'.join(items) + "</div>"


def stage(inner, caption):
    return f'<div class="stage">{inner}<div class="cap">{caption}</div></div>'


def row(*items):
    return '<div class="stages">' + "".join(items) + "</div>"


def linked_of(t):
    return ", ".join(f"{p['n']:02d}번" for p in PROBS if p["t"] == t)


def lesson(no, sub, concept_body, practice_qs, cols=1, pre=""):
    title = TYPES[no]
    head = (f'<div class="lh"><span class="ln">{no}차시</span>'
            f'<div><div class="lt">{title}</div><div class="ls">수학 5-2 · {sub}</div></div>'
            f'<span class="linked">오답노트 {linked_of(no)}</span></div>')
    cls = "grid2" if cols == 2 else "grid1"
    qs = "".join(f'<div class="dr"><span class="qn">{i + 1}</span>{q}</div>' for i, q in enumerate(practice_qs))
    return (f'<section class="lesson">{head}{concept_body}</section>'
            f'<section class="lesson"><div class="pt">따라 해 봐요 · {no}차시 {title}</div>{pre}<div class="{cls}">{qs}</div></section>')


def concept(title, body):
    return f'<div class="concept blk"><div class="ct">{title}</div>{body}</div>'


def side(t):
    return f'<div class="side">{t}</div>'


def rule(body):
    return f'<div class="rule blk"><span class="rt">기억해요</span>{body}</div>'


def careful(body):
    return f'<div class="careful blk"><b>조심!</b> {body}</div>'


def ans(unit=""):
    return f'<div class="wans">(&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;{unit})</div>'


def ansline():
    return '<div class="ansline">답 <i></i></div>'


def fig(svg):
    return f'<div class="fig">{svg}</div>'


def tbl(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in rw) + "</tr>" for rw in rows)
    return f'<table class="tbl"><tr>{h}</tr>{r}</table>'


# ---------- 그림 도우미 ----------
def hidden_red(w, h, d):
    """보이지 않는 모서리 3개를 빨간 점선으로, 보이지 않는 꼭짓점에 동그라미."""
    V = vert3(w, h, d)

    def ex(Pj):
        o = [_line(Pj(V["ㅁ"]), Pj(V[b]), dash=True, sw=2.2, col=RED) for b in "ㅂㅇㄱ"]
        x, y = Pj(V["ㅁ"])
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{RED}" stroke-width="2"/>')
        return o
    return ex


def vertex_edges(w, h, d, v="ㄷ", col=RED):
    """한 꼭짓점에서 만나는 모서리 3개를 굵게."""
    V = vert3(w, h, d)
    nb = [e.replace(v, "") for e in ["ㄷㄴ", "ㄷㄹ", "ㄷㅅ"]] if v == "ㄷ" else []

    def ex(Pj):
        o = [_line(Pj(V[v]), Pj(V[b]), sw=3.2, col=col) for b in nb]
        x, y = Pj(V[v])
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        return o
    return ex


def dot_at(w, h, d, v, col=RED):
    V = vert3(w, h, d)

    def ex(Pj):
        x, y = Pj(V[v])
        return [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}"/>']
    return ex


TOP_COL = {n: G for n in "ㄱㄴㄷㄹ"}
TOP_COL.update({n: BLUE for n in "ㅁㅂㅅㅇ"})


CSS = BASE_CSS + """
@page { size: A4; margin: 12mm 14mm 14mm; }
body { font-size: 11pt; }
.blk { break-inside: avoid; }
.cover .t1 { font-size: 12pt; color: #1d6b4f; font-weight: bold; }
.cover .t2 { font-size: 24pt; font-weight: bold; margin: 2mm 0 1mm; }
.cover .t3 { font-size: 11.5pt; color: #444; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 4mm; margin-bottom: 6mm; display: flex; justify-content: space-between; }
.cover .t3 span.f { display: inline-block; border-bottom: 1px solid #000; width: 26mm; margin-left: 2mm; }
.how { border: 1px solid #1d6b4f; padding: 4mm 5mm; margin-bottom: 6mm; line-height: 1.9; }
.how b { color: #1d6b4f; }
table.toc { width: 100%; border-collapse: collapse; }
table.toc td { padding: 2.6mm 2mm; border-bottom: 1px dotted #bbb; }
table.toc td.n { width: 16mm; color: #1d6b4f; font-weight: bold; }
table.toc td.l { width: 62mm; color: #777; font-size: 9.5pt; text-align: right; }
.lesson { break-before: page; }
.lh { display: flex; align-items: center; gap: 4mm; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; margin-bottom: 4mm; }
.ln { background: #1d6b4f; color: #fff; font-weight: bold; font-size: 12pt; padding: 1.5mm 3mm; white-space: nowrap; }
.lt { font-size: 16pt; font-weight: bold; }
.ls { font-size: 10pt; color: #555; }
.linked { margin-left: auto; font-size: 9pt; color: #1d6b4f; border: 1px solid #1d6b4f; padding: 0.5mm 2.5mm; white-space: nowrap; }
.concept { border: 1.5px solid #3f78b5; padding: 4mm 5mm; margin-bottom: 6mm; }
.ct { font-weight: bold; color: #24548a; margin-bottom: 1.5mm; font-size: 12pt; }
.side { line-height: 2; margin: 2.5mm 0; }
.stages { display: flex; align-items: center; justify-content: center; gap: 8mm; margin: 4mm 0; flex-wrap: wrap; }
.stage { text-align: center; }
.cap { font-size: 9.5pt; color: #333; line-height: 1.5; margin-top: 1mm; }
.stages .stage .cap { min-height: 3em; }
.arr { color: #1d6b4f; font-size: 14pt; margin-bottom: 11mm; }
.rule { background: #d6ebe0; padding: 3mm 4mm; margin-bottom: 6mm; line-height: 1.9; }
.rt { display: inline-block; background: #1d6b4f; color: #fff; font-size: 9.5pt; font-weight: bold; padding: 0 2mm; margin-right: 3mm; }
.careful { background: #fff7e0; padding: 3mm 4mm; margin-bottom: 6mm; line-height: 1.9; }
.careful b:first-child { color: #9a6b00; }
.tbl { width: 100%; border-collapse: collapse; margin: 3mm 0 1mm; font-size: 10.5pt; }
.tbl th, .tbl td { border: 1px solid #999; padding: 1.8mm 2.5mm; text-align: center; }
.tbl th { background: #eef3f0; width: 16mm; }
.pt { font-weight: bold; color: #1d6b4f; font-size: 12pt; margin: 0 0 6mm; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; }
.grid2 > .dr { line-height: 2.1; margin-bottom: 26mm; break-inside: avoid; }
.grid1 > .dr { line-height: 2.1; margin-bottom: 30mm; break-inside: avoid; }
.qn { color: #1d6b4f; font-weight: bold; margin-right: 2mm; }
.wans { text-align: right; margin-top: 1mm; }
.answers { break-before: page; }
.answers h2 { font-size: 16pt; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; margin: 0 0 4mm; }
.answers .cols { columns: 2; column-gap: 8mm; }
.ag { break-inside: avoid; margin-bottom: 9mm; }
.ag .h { font-weight: bold; color: #1d6b4f; margin-bottom: 1mm; }
.ag .items { line-height: 2.1; font-size: 10.5pt; padding-left: 4mm; }
"""
CSS += """
.ansline { display: flex; gap: 2mm; margin-top: 3mm; }
.ansline i { flex: 1; border-bottom: 1px solid #000; }
.infobox { font-size: 10.5pt; }
.pre { margin: 0 0 5mm; display: flex; justify-content: center; }
.grid1 > .dr.tight { margin-bottom: 18mm; }
.tbl td.y { color: #1d6b4f; font-weight: bold; }
"""

# ---------- 1차시 ----------
NB = netB()
NC = netC()
L1 = lesson(1, "같은 점선이라도 뜻이 달라요", "".join([
    concept("겨냥도의 점선과 전개도의 점선", (
        side("<b>겨냥도</b>는 상자를 보이는 대로 그린 그림이고, <b>전개도</b>는 상자를 모서리를 따라 잘라서 펼친 그림이에요. "
             "두 그림 모두 실선과 점선을 쓰지만 뜻이 달라요.")
        + row(
            stage(cuboid(6, 4, 5, s=16, extra=hidden_red(6, 4, 5)), "겨냥도<br>점선 = <b>안 보이는</b> 모서리"),
            stage(NB.svg(scale=1.0), "전개도<br>점선 = <b>접는</b> 곳, 실선 = <b>자른</b> 곳"),
        )
        + tbl(["", "실선", "점선"], [
            ["겨냥도", "보이는 모서리", "보이지 않는 모서리"],
            ["전개도", "잘린 모서리(바깥 테두리)", "잘리지 않은 모서리(접는 선)"]])
        + side("전개도에서 점선은 언제나 <b>5개</b>예요. 면 6개가 한 덩어리로 붙어 있으려면 5군데에서 이어져야 하거든요.")
    )),
    rule("겨냥도의 점선은 <b>안 보여요</b>&emsp;·&emsp;전개도의 점선은 <b>접어요</b>&emsp;·&emsp;전개도의 실선은 가위로 <b>잘라요</b>"),
    careful("오답노트 01번에서 서인이는 잘린 모서리를 점선, 잘리지 않은 모서리를 실선으로 거꾸로 골랐어요. "
            "전개도를 보면 바깥 테두리가 실선이에요. 바깥 테두리는 가위로 자른 곳이니까 <b>잘린 모서리 = 실선</b>이에요."),
]), [
    "알맞은 말에 ○표 하세요." + choice_box(f"직육면체의 겨냥도에서 보이지 않는 모서리는 {two('실선', '점선')}으로 그립니다."),
    "알맞은 말에 ○표 하세요." + choice_box(f"직육면체의 전개도에서 잘린 모서리는 {two('실선', '점선')}으로, 접는 선은 {two('실선', '점선')}으로 그립니다."),
    "직육면체의 전개도입니다. 점선은 모두 몇 개인가요?" + fig(NC.svg(scale=1.0)) + ans("개"),
    "보이지 않는 모서리 3개를 점선으로 그려 넣어 겨냥도를 완성하세요." + fig(cuboid(7, 4, 6, s=17, hidden=False)),
], cols=2)

# ---------- 2차시 ----------
F2 = (6, 4, 7)
L2 = lesson(2, "평행한 면 하나만 빼면 모두 수직", "".join([
    concept("꼭짓점 이름부터 바르게 읽어요", (
        side("교과서의 직육면체는 꼭짓점 이름을 이렇게 붙여요. 윗면에 <span style='color:#1d6b4f'><b>ㄱ ㄴ ㄷ ㄹ</b></span>, "
             "그 <b>바로 아래</b>에 차례로 <span style='color:#24548a'><b>ㅁ ㅂ ㅅ ㅇ</b></span>이 있어요.")
        + row(
            stage(cuboid(*F2, s=17, labels=True, label_col=TOP_COL), "ㄱ 아래 ㅁ, ㄴ 아래 ㅂ<br>ㄷ 아래 ㅅ, ㄹ 아래 ㅇ"),
            stage(cuboid(*F2, s=17, labels=True, shade=["back"]), "색칠한 면 = 면 ㄱㅁㅇㄹ<br>(뒤쪽 면)"),
        )
        + side("한 면과 <b>평행한</b> 면은 마주 보는 면 1개뿐이에요. 자기 자신과 평행한 면을 빼면 남은 <b>4개</b> 면이 모두 수직이에요.")
        + tbl(["색칠한 면", "평행한 면(1개)", "수직인 면(4개)"],
              [[face_name("back"), face_name("front"), perp_text("back").replace(", 면 ㄷ", ",<br>면 ㄷ")]])
    )),
    rule("① 색칠한 면 이름 읽기 ② 마주 보는 면 1개 지우기 ③ <b>남은 4개</b>가 수직인 면&emsp;·&emsp;면 이름은 네 꼭짓점을 한 바퀴 돌며 읽어요"),
    careful("오답노트 07번 그림에서는 <b>ㄷ과 ㅁ이 거의 겹쳐</b> 보여요. 서인이는 면 ㄱㄴㅂㅁ을 'ㄴㅂㄷㄱ'으로 썼어요. "
            "ㅁ은 ㄱ 바로 아래 숨은 점, ㄷ은 앞쪽 위 점이에요. 다 쓴 뒤 '이 네 점이 한 면 위에 있나?' 짚어 보세요."),
]), [
    f"면 ㄱㄴㄷㄹ과 평행한 면을 찾아 쓰세요.{ansline()}",
    f"면 ㄴㅂㅅㄷ과 수직인 면을 모두 찾아 쓰세요.{ansline()}",
    f"면 ㄷㅅㅇㄹ과 수직인 면을 모두 찾아 쓰세요.{ansline()}",
    f"직육면체에서 한 면과 수직인 면은 모두 몇 개인가요?{ans('개')}",
], pre=f'<div class="pre">{cuboid(*F2, s=17, labels=True)}</div>')

# ---------- 3차시 ----------
F3 = (6, 4, 5)
L3 = lesson(3, "숨은 것은 점선 3개, 꼭짓점 1개", "".join([
    concept("겨냥도에서 보이지 않는 것 찾기", (
        side("겨냥도에서 보이지 않는 것은 <b>점선</b>으로 그려요. 점선이 몇 개인지, 점선끼리 만나는 숨은 꼭짓점이 몇 개인지 세면 돼요.")
        + row(
            stage(cuboid(*F3, s=16, extra=hidden_red(*F3)), "보이지 않는 모서리 <b>3개</b><br>보이지 않는 꼭짓점 <b>1개</b>"),
            stage(cuboid(*F3, s=16, shade=["top", "front", "right"]), "보이는 면 <b>3개</b><br>(위, 앞, 오른쪽)"),
        )
        + tbl(["", "보이는 것", "보이지 않는 것", "모두"], [
            ["면", SEEN["면"][0], SEEN["면"][1], CUBOID["면"]],
            ["모서리", SEEN["모서리"][0], SEEN["모서리"][1], CUBOID["모서리"]],
            ["꼭짓점", SEEN["꼭짓점"][0], SEEN["꼭짓점"][1], CUBOID["꼭짓점"]]])
        + side("보이는 것 = 모두 − 보이지 않는 것. 그래서 보이는 모서리는 12 − 3 = <b>9개</b>, 보이는 꼭짓점은 8 − 1 = <b>7개</b>예요.")
    )),
    rule("보이지 않는 것: 면 3 · 모서리 3 · 꼭짓점 1&emsp;&emsp;보이는 것: 면 3 · 모서리 9 · 꼭짓점 7"),
    careful("오답노트 11번에서 서인이는 모서리를 모두(12개) 세서 12 − 1 = 11이라고 했어요. "
            "'보이는', '보이지 않는'에 동그라미를 치고, 그 말에 맞는 것만 세요."),
]), [
    f"보이는 모서리는 몇 개인가요?{ans('개')}",
    f"보이지 않는 면은 몇 개인가요?{ans('개')}",
    f"보이는 꼭짓점의 수와 보이지 않는 모서리의 수의 합은 몇 개인가요?{ans('개')}",
    f"보이는 면의 수와 보이는 모서리의 수의 합은 몇 개인가요?{ans('개')}",
], cols=2, pre=f'<div class="pre">{cuboid(5, 6, 5, s=17)}</div>')

# ---------- 4차시 ----------
N13 = net13()
L13 = N13.point_labels()
NB_LAB = NB.point_labels()
NC_LAB = NC.point_labels()
L4 = lesson(4, "같은 꼭짓점이 여러 번 나와요", "".join([
    concept("오답노트 13번 전개도를 접어 보면", (
        side("먼저 가장 넓은 면 하나를 <b>앞면</b>으로 정해요. 그 위가 윗면, 옆으로 오른쪽 면·뒷면·왼쪽 면, 아래로 내려온 면이 밑면이에요.")
        + row(stage(N13.svg(show=list(L13), shade=(), face_text=[(0, "왼쪽"), (1, "앞"), (2, "위"), (3, "오른쪽"), (4, "뒤"), (5, "밑")], scale=1.05),
                    "펼친 그림에 꼭짓점 이름을 모두 쓴 것"),
              stage(cuboid(6, 5, 2, s=15, k=0.9, labels=True), "접은 상자"))
        + side("한 꼭짓점에서는 면이 3개 만나요. 그래서 펼치면 <b>같은 이름이 여러 번</b> 나와요. 위 전개도에서 ㄱ도 3번, ㅁ도 3번 나와요.")
        + side("이름을 모를 때는 <b>맞닿는 모서리</b>를 찾아요. 뒷면의 윗변은 접으면 윗면의 ㄹ–ㄱ과 붙어요. 그래서 ㄹ 반대쪽 끝은 ㄱ이에요.")
    )),
    rule("① 앞면 정하기 ② 이웃한 면은 맞닿은 모서리부터 이름 붙이기 ③ 접으면 붙는 변은 <b>길이가 같아요</b>"),
    careful("오답노트 13번에서 서인이는 ㄹ 바로 옆이라고 ㄹ을 또 썼어요. 한 면의 네 꼭짓점은 <b>모두 다른 이름</b>이에요. "
            "뒷면 ㄹㄱㅁㅇ에 ㄹ이 두 번 들어갈 수 없어요."),
]), [
    "전개도를 접었을 때 □ 안에 알맞은 기호를 써넣으세요."
    + fig(NB.svg(show=[(2, 0), (7, 0), (0, 2), (2, 2), (7, 2), (9, 2), (14, 2), (0, 5), (2, 5), (7, 5), (9, 5), (14, 5)],
                 boxes=[(2, 7), (7, 7)], scale=1.15)),
    "전개도를 접었을 때 □ 안에 알맞은 기호를 써넣으세요."
    + fig(NC.svg(show=[(0, 4), (4, 4), (6, 4), (10, 4), (12, 4), (0, 7), (4, 7), (6, 7), (10, 7), (12, 7)],
                 boxes=[(4, 0), (6, 0)], scale=1.15)),
    f"1번 전개도를 접었을 때 꼭짓점 ㄱ이 되는 점은 전개도에 모두 몇 개 있나요?{ans('개')}",
    f"정육면체의 전개도를 접었을 때 한 꼭짓점에서 만나는 면은 몇 개인가요?{ans('개')}",
])

# ---------- 5차시 ----------
F5 = (6, 4, 5)
L5 = lesson(5, "6 · 12 · 8, 그리고 3 · 3 · 4", "".join([
    concept("수를 외우기 전에 손가락으로 짚어 봐요", (
        row(
            stage(cuboid(*F5, s=15, shade=["top", "front", "right"], extra=dot_at(*F5, "ㄷ")), "꼭짓점 ㄷ에서 만나는<br><b>면 3개</b>"),
            stage(cuboid(*F5, s=15, extra=vertex_edges(*F5, "ㄷ")), "꼭짓점 ㄷ에서 만나는<br><b>모서리 3개</b>"),
        )
        + tbl(["", "직육면체", "정육면체"], [
            ["면 / 모서리 / 꼭짓점", "6 / 12 / 8", "6 / 12 / 8"],
            ["서로 평행한 면", "3쌍", "3쌍"],
            ["한 꼭짓점에서 만나는 면", "3개", "3개"],
            ["한 꼭짓점에서 만나는 모서리", "3개", "3개"],
            ["한 면과 수직인 면", "4개", "4개"]])
        + side("직육면체와 정육면체는 모양만 다르고 이 수들은 모두 같아요. 평행한 면은 위–아래, 앞–뒤, 왼쪽–오른쪽 <b>3쌍</b>이에요.")
    )),
    rule("면 6 · 모서리 12 · 꼭짓점 8&emsp;·&emsp;평행한 면 3쌍&emsp;·&emsp;한 꼭짓점에서 면 3개, 모서리 3개&emsp;·&emsp;한 면과 수직인 면 4개"),
    careful("오답노트 15번에서 서인이는 '한 꼭짓점에서 만나는 <b>면</b>'을 모서리 수 12로 썼어요. "
            "문제에서 '면', '모서리', '꼭짓점' 중 무엇을 묻는지 <b>밑줄</b>을 긋고, '한 꼭짓점에서'가 붙었는지 확인해요."),
]), [
    f"직육면체의 모서리의 수와 꼭짓점의 수의 차는 몇 개인가요?{ans('개')}",
    f"정육면체에서 한 꼭짓점에서 만나는 면의 수와 서로 평행한 면의 쌍의 수의 합을 구하세요.{ans()}",
    f"직육면체의 면의 수와 한 면과 수직인 면의 수의 곱을 구하세요.{ans()}",
    "■ + ▲ − ●의 값을 구하세요." + choice_box("· 직육면체의 꼭짓점은 ■개<br>· 한 꼭짓점에서 만나는 모서리는 ▲개<br>· 서로 평행한 면은 ●쌍") + ans(),
], cols=2)

# ---------- 6차시 ----------
N16 = net16()
NOTE16 = [(2.5, 13, "5", 0, 15, "#555"), (8.5, 13, "7", 0, 15, RED), (14.5, 13, "5", 0, 15, RED), (20.5, 13, "7", 0, 15, RED),
          (24, 9, "8", 9, 4, BLUE), (0, 9, "8", -10, 4, "#555"), (2.5, 20, "5", 0, 15, "#555"), (5, 16.5, "7", 9, 4, "#555"),
          (20.5, 0, "7", 0, -6, "#555"), (24, 2.5, "5", 9, 4, "#555")]
NB2 = netB()
NC2 = netC()
CC = cube_cross(3, s=13)
N16p = net16(3, 4, 6, s=9)
L6 = lesson(6, "변마다 길이를 먼저 적어요", "".join([
    concept("오답노트 16번: 가로 5 cm, 세로 7 cm, 높이 8 cm", (
        side("전개도의 변은 모두 직육면체의 모서리예요. 그래서 변의 길이는 <b>5, 7, 8 cm 중 하나</b>예요. 변마다 길이를 먼저 적어요.")
        + row(stage(cuboid(5, 8, 7, s=11, shade=["bottom"], dims={"w": "5 cm", "d": "7 cm", "h": "8 cm"}), "겨냥도"),
              stage(N16.svg(shade=[5], notes=NOTE16, dims=[(5, 13, 24, 13, "㉠", 1)], scale=1.15), "빨간 수만 ㉠에 들어가요"))
        + side(f"㉠의 점선 호는 색칠한 면 <b>오른쪽</b>에서 시작해요. ㉠ {EQ} 7 {P} 5 {P} 7 {EQ} <b>19 cm</b>, ㉡은 옆면의 높이 <b>8 cm</b>예요.")
    )),
    rule("① 겨냥도에서 가로·세로·높이 확인 ② 전개도의 변마다 길이 적기 ③ 호(또는 선)가 <b>시작하고 끝나는 곳</b> 사이만 더하기"),
    careful("오답노트 16번에서 서인이는 ㉠을 39 cm라고 했어요. 호 밖에 있는 변까지 더하거나 같은 변을 두 번 더하면 이렇게 커져요. "
            "㉠은 띠 전체(5 + 7 + 5 + 7 = 24 cm)보다 길 수 없어요."),
]), [
    "가로 5 cm, 세로 2 cm, 높이 3 cm인 직육면체의 전개도입니다. ㉠과 ㉡은 각각 몇 cm인가요?"
    + fig(NB2.svg(dims=[(7, 5, 14, 5, "㉠", 1), (14, 2, 14, 5, "㉡", -1)], scale=1.1))
    + '<div class="wans">㉠ (&emsp;&emsp;&emsp;cm)&emsp;㉡ (&emsp;&emsp;&emsp;cm)</div>',
    "가로 4 cm, 세로 2 cm, 높이 3 cm인 직육면체의 전개도입니다. ㉠과 ㉡은 각각 몇 cm인가요?"
    + fig(NC2.svg(dims=[(4, 0, 4, 4, "㉠", 1), (0, 7, 6, 7, "㉡", 1)], scale=1.1))
    + '<div class="wans">㉠ (&emsp;&emsp;&emsp;cm)&emsp;㉡ (&emsp;&emsp;&emsp;cm)</div>',
    "한 모서리가 3 cm인 정육면체의 전개도입니다. ㉠은 몇 cm인가요?"
    + fig(CC.svg(dims=[(6, 6, 12, 6, "㉠", 1)], scale=1.0)) + ans("cm"),
    "가로 3 cm, 세로 4 cm, 높이 6 cm인 직육면체의 전개도입니다. ㉠과 ㉡은 각각 몇 cm인가요?"
    + fig(N16p.svg(shade=[5], dims=[(3, 9, 14, 9, "㉠", 1), (14, 3, 14, 9, "㉡", -1)], scale=1.0))
    + '<div class="wans">㉠ (&emsp;&emsp;&emsp;cm)&emsp;㉡ (&emsp;&emsp;&emsp;cm)</div>',
], cols=2)

# ---------- 7차시 ----------
L7 = lesson(7, "끈이 지나가는 모서리를 세어요", "".join([
    concept("오답노트 20번: 한 모서리 16 cm, 매듭 18 cm", (
        side("끈은 상자 위에서 <b>열십자(+)</b>로 만나요. 가로 방향으로 한 바퀴, 세로 방향으로 한 바퀴, 모두 <b>두 바퀴</b>예요. "
             "점선은 뒤쪽과 아래쪽으로 지나가는 끈이에요.")
        + row(stage(giftbox(16, 16, 16, s=8, dims={"h": "16 cm"}), "끈이 두 바퀴 감겨 있어요"))
        + tbl(["", "지나가는 길이", "합"], [
            ["가로 방향 한 바퀴", "16 + 16 + 16 + 16", "64 cm"],
            ["세로 방향 한 바퀴", "16 + 16 + 16 + 16", "64 cm"],
            ["매듭", "", "18 cm"],
            ["모두", "16 × 8 + 18", "<b>146 cm</b>"]])
        + side(f"직육면체 상자라면 가로 2번, 세로 2번, 높이 <b>4번</b>이에요. 높이는 두 바퀴 모두 지나가니까요.")
    )),
    rule(f"열십자로 묶은 끈 = 가로 {X} 2 {P} 세로 {X} 2 {P} 높이 {X} 4 {P} 매듭&emsp;(정육면체는 한 모서리 {X} 8 {P} 매듭)"),
    careful("오답노트 20번에서 서인이는 16 × 4 = 64(한 바퀴)까지 구하고 멈췄어요. 위에서 끈이 + 모양으로 만나면 두 바퀴예요. "
            "보이지 않는 아래쪽에도 끈이 지나가니 손가락으로 끈을 따라가며 16을 몇 번 지나는지 세요."),
]), [
    f"한 모서리가 10 cm인 정육면체 모양의 상자를 열십자로 끈으로 묶었습니다. 매듭에 15 cm를 썼다면 사용한 끈은 모두 몇 cm인가요?{ans('cm')}",
    "가로 30 cm, 세로 20 cm, 높이 10 cm인 상자를 그림처럼 묶었습니다. 매듭에 20 cm를 썼다면 사용한 끈은 모두 몇 cm인가요?"
    + fig(giftbox(30, 10, 20, s=3.6, dims={"w": "30 cm", "h": "10 cm", "d": "20 cm"})) + ans("cm"),
    f"한 모서리가 8 cm인 정육면체 모양의 상자를 <b>한 방향으로만 한 바퀴</b> 끈으로 둘렀습니다. 매듭에 12 cm를 썼다면 사용한 끈은 모두 몇 cm인가요?{ans('cm')}",
    f"정육면체 모양의 상자를 열십자로 묶는 데 끈을 모두 100 cm 썼습니다. 매듭에 20 cm를 썼다면 상자의 한 모서리는 몇 cm인가요?{ans('cm')}",
])

ANS = [
    (1, ["1. 점선", "2. 실선, 점선", "3. 5개", "4. 숨은 꼭짓점(ㄱ 바로 아래)에서 왼쪽 아래, 오른쪽 뒤, 위로 점선 3개"]),
    (2, [f"1. {face_name('bottom')}", f"2. {perp_text('front')}", f"3. {perp_text('right')}", "4. 4개"]),
    (3, ["1. 9개", "2. 3개", "3. 10개 (7 + 3)", "4. 12개 (3 + 9)"]),
    (4, [f"1. 왼쪽 {NB_LAB[(2, 7)]}, 오른쪽 {NB_LAB[(7, 7)]}", f"2. 왼쪽 {NC_LAB[(4, 0)]}, 오른쪽 {NC_LAB[(6, 0)]}",
         f"3. {sum(1 for v in NB_LAB.values() if v == 'ㄱ')}개", "4. 3개"]),
    (5, ["1. 4개 (12 − 8)", "2. 6 (3 + 3)", "3. 24 (6 × 4)", "4. 8 (8 + 3 − 3)"]),
    (6, ["1. ㉠ 7 cm (2 + 5), ㉡ 3 cm", "2. ㉠ 4 cm, ㉡ 6 cm (4 + 2)", "3. 6 cm (3 + 3)", "4. ㉠ 11 cm (4 + 3 + 4), ㉡ 6 cm"]),
    (7, ["1. 95 cm (10 × 8 + 15)", "2. 160 cm (30 × 2 + 20 × 2 + 10 × 4 + 20)", "3. 44 cm (8 × 4 + 12)", "4. 10 cm ((100 − 20) ÷ 8)"]),
]


def verify():
    check()
    for n, dims in ((NB, (5, 3, 2)), (NC, (4, 3, 2)), (N13, (6, 5, 2)), (N16, (5, 8, 7)), (NB2, (5, 3, 2)), (NC2, (4, 3, 2)),
                    (CC, (3, 3, 3)), (N16p, (3, 6, 4))):
        n.check(*dims)
    assert NC.folds() == 5
    assert set(perpendicular("front")) == {"top", "bottom", "left", "right"}
    assert NB_LAB[(2, 7)] == "ㅁ" and NB_LAB[(7, 7)] == "ㅇ" and NC_LAB[(4, 0)] == "ㄴ" and NC_LAB[(6, 0)] == "ㄱ"
    assert sum(1 for v in NB_LAB.values() if v == "ㄱ") == 3
    assert sum(1 for v in L13.values() if v == "ㄱ") == 3 and sum(1 for v in L13.values() if v == "ㅁ") == 3
    assert 12 - 8 == 4 and 6 * 4 == 24 and 8 + 3 - 3 == 8
    assert 2 + 5 == 7 and 4 + 2 == 6 and 4 + 3 + 4 == 11
    assert string_len(10, 10, 10, 15) == 95 and string_len(30, 20, 10, 20) == 160 and 8 * 4 + 12 == 44
    assert string_len(10, 10, 10, 20) == 100


LESSONS = [L1, L2, L3, L4, L5, L6, L7]


def main():
    verify()
    toc = "".join(f'<tr><td class="n">{n}차시</td><td>{t}</td><td class="l">오답노트 {linked_of(n)}</td></tr>'
                  for n, t in TYPES.items())
    cover = (
        '<section class="cover"><div class="t1">단원평가 심화 1회 오답노트와 함께 보는</div>'
        '<div class="t2">직육면체 차근차근</div>'
        '<div class="t3"><span>수학 5-2 · 5. 직육면체</span><span>이름<span class="f"></span></span></div>'
        '<div class="how"><b>이렇게 공부해요</b><br>'
        '① 차시마다 앞쪽은 <b>개념</b>, 뒤쪽은 <b>따라 해 봐요</b>예요. 그림을 먼저 보고 읽어요.<br>'
        '② <b>기억해요</b>를 가리고 말해 본 뒤, 맞았는지 확인해요.<br>'
        '③ <b>조심!</b>은 오답노트 문제에서 서인이가 실수한 곳이에요.<br>'
        '④ 다 풀면 마지막 쪽에서 채점하고, 오답노트와 워크시트를 풀어 봐요.</div>'
        f'<table class="toc">{toc}</table></section>'
    )
    a = "".join(f'<div class="ag"><div class="h">{n}차시 {TYPES[n]}</div><div class="items">{"<br>".join(it)}</div></div>'
                for n, it in ANS)
    answers = f'<section class="answers"><h2>정답</h2><div class="cols">{a}</div></section>'
    html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            f'<title>직육면체 워크북 1217</title><style>{CSS}</style></head><body>{cover}{"".join(LESSONS)}{answers}</body></html>')
    with open("workbook.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
