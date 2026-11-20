"""워크북: 11월 20일 오답 3문제의 개념을 3차시로 쉽게 익힌다(차시마다 개념 쪽 + 연습 쪽).

python3 build_workbook.py  ->  workbook.html
node ../render_pdf.js workbook.html workbook.pdf
"""

from fractions import Fraction as F

from common import X, EQ, M, P, LT, BOX, BASE_CSS, TYPES, PROBS, eqbox, bounce_svg, biggest_below, check

G = "#1d6b4f"


# ---------- 그림 ----------
def stages(*items):
    return '<div class="stages">' + '<div class="arr">→</div>'.join(items) + "</div>"


def stage(inner, caption):
    return f'<div class="stage">{inner}<div class="cap">{caption}</div></div>'


def below_line(lo, hi, v, v_lab, width=380):
    """lo~hi 자연수 수직선, v에 빨간 점, v보다 작은 자연수에 초록 동그라미, 가장 큰 것은 진하게."""
    x0, x1, y = 20, width - 20, 32
    step = (x1 - x0) / (hi - lo)
    best = biggest_below(v)
    s = [f'<svg viewBox="0 0 {width} 74" width="{width}" height="74">',
         f'<line x1="5" y1="{y}" x2="{width - 5}" y2="{y}" stroke="#000" stroke-width="1.3"/>']
    for k in range(hi - lo + 1):
        x = x0 + k * step
        n = lo + k
        s.append(f'<line x1="{x}" y1="{y - 6}" x2="{x}" y2="{y + 6}" stroke="#000" stroke-width="1.3"/>')
        s.append(f'<text x="{x}" y="{y + 26}" font-size="13" text-anchor="middle" font-weight="bold">{n}</text>')
        if n < v:
            s.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{"#d6ebe0" if n == best else "none"}" stroke="{G}" stroke-width="{2.6 if n == best else 1.4}"/>')
        else:
            s.append(f'<text x="{x}" y="{y + 4}" font-size="13" text-anchor="middle" fill="#c0392b">✗</text>' if n != v else "")
    x = x0 + (float(v) - lo) * step
    s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#c0392b"/>')
    s.append(f'<text x="{x}" y="{y - 12}" font-size="12" text-anchor="middle" fill="#c0392b">{v_lab}</text>')
    s.append("</svg>")
    return "".join(s)


def hour_svg(full, minutes, width=580):
    """시간 막대: 1시간 = 10칸(한 칸 6분). full시간 + minutes분."""
    x0, y, h = 10, 14, 26
    unit = (width - 20) / (full + 1)
    s = [f'<svg viewBox="0 0 {width} 92" width="{width}" height="92">']
    for i in range(full + 1):
        for j in range(10):
            xx = x0 + i * unit + j * unit / 10
            if i < full:
                fill = "#d6ebe0"
            else:
                fill = "#fde3b0" if (j + 1) * 6 <= minutes else "#fff"
            s.append(f'<rect x="{xx}" y="{y}" width="{unit / 10}" height="{h}" fill="{fill}" stroke="#999" stroke-width="0.6"/>')
        s.append(f'<rect x="{x0 + i * unit}" y="{y}" width="{unit}" height="{h}" fill="none" stroke="#000" stroke-width="1.4"/>')
        lab = "1시간 = 60분" if i < full else f"{minutes}분 = {F(minutes, 60).numerator * 10 // F(minutes, 60).denominator / 10 if False else ''}"
        s.append(f'<text x="{x0 + i * unit + unit / 2}" y="{y + h + 18}" font-size="11.5" text-anchor="middle" fill="{G if i < full else "#9a6b00"}">'
                 f'{"1시간" if i < full else f"{minutes}분 = 0.{minutes // 6}시간"}</text>')
    s.append(f'<text x="{width / 2}" y="{y + h + 40}" font-size="12" text-anchor="middle">한 칸 = 6분 = 0.1시간</text>')
    s.append("</svg>")
    return "".join(s)


def range_line(lo, hi, a, b, a_lab, b_lab, width=360):
    """lo~hi 자연수 수직선, a와 b에 빨간 점, 사이 자연수에 초록 동그라미."""
    x0, x1, y = 20, width - 20, 30
    step = (x1 - x0) / (hi - lo)
    s = [f'<svg viewBox="0 0 {width} 70" width="{width}" height="70">',
         f'<line x1="5" y1="{y}" x2="{width - 5}" y2="{y}" stroke="#000" stroke-width="1.3"/>']
    for k in range(hi - lo + 1):
        x = x0 + k * step
        s.append(f'<line x1="{x}" y1="{y - 6}" x2="{x}" y2="{y + 6}" stroke="#000" stroke-width="1.3"/>')
        s.append(f'<text x="{x}" y="{y + 24}" font-size="13" text-anchor="middle" font-weight="bold">{lo + k}</text>')
        if (a < lo + k < b) if b is not None else (a < lo + k <= int(a) + 1):
            s.append(f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{G}" stroke-width="2"/>')
    for v, lab in ((a, a_lab), (b, b_lab)):
        if v is None:
            continue
        x = x0 + (v - lo) * step
        s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#c0392b"/>')
        s.append(f'<text x="{x}" y="{y - 11}" font-size="12" text-anchor="middle" fill="#c0392b">{lab}</text>')
    s.append("</svg>")
    return "".join(s)




# ---------- 블록 ----------
def linked_of(t):
    return ", ".join(f"{p['n']}번" for p in PROBS if p["t"] == t)


def lesson(no, sub, concept_body, practice_qs, cols=1):
    title = TYPES[no]
    head = (f'<div class="lh"><span class="ln">{no}차시</span>'
            f'<div><div class="lt">{title}</div><div class="ls">수학 · {sub}</div></div>'
            f'<span class="linked">오답노트 {linked_of(no)}</span></div>')
    cls = "grid2" if cols == 2 else "grid1"
    qs = "".join(f'<div class="dr"><span class="qn">{i + 1}</span>{q}</div>' for i, q in enumerate(practice_qs))
    return (f'<section class="lesson">{head}{concept_body}</section>'
            f'<section class="lesson"><div class="pt">따라 해 봐요 · {no}차시 {title}</div><div class="{cls}">{qs}</div></section>')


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


def big(t):
    return f'<div class="bignum">{t}</div>'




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
.stages { display: flex; align-items: center; justify-content: center; gap: 4mm; margin: 4mm 0; flex-wrap: wrap; }
.stage { text-align: center; }
.cap { font-size: 9.5pt; color: #333; line-height: 1.5; margin-top: 1mm; }
.stages .stage .cap { min-height: 3em; }
.arr { color: #1d6b4f; font-size: 14pt; margin-bottom: 11mm; }
.bignum { font-size: 14pt; padding: 2mm 3mm; white-space: nowrap; }
.ga { border-bottom: 3px solid #e69500; padding: 0 1mm; }
.na { border-bottom: 3px solid #3f78b5; padding: 0 1mm; }
table.pv { border-collapse: collapse; margin: 0 auto; font-size: 13pt; }
table.pv th { font-size: 9pt; font-weight: normal; color: #555; padding: 1mm 2mm; line-height: 1.2; }
table.pv td { width: 2.1em; height: 1.7em; text-align: center; border: 1px solid #999; }
table.pv td.dt { width: 0.8em; border-left: none; border-right: none; color: #c0392b; font-weight: bold; }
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
.dr .eqbox, .dr .eqcol { margin-left: 7mm; }
.answers { break-before: page; }
.answers h2 { font-size: 16pt; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; margin: 0 0 4mm; }
.answers .cols { columns: 2; column-gap: 8mm; }
.ag { break-inside: avoid; margin-bottom: 9mm; }
.ag .h { font-weight: bold; color: #1d6b4f; margin-bottom: 1mm; }
.ag .items { line-height: 2.1; font-size: 10.5pt; padding-left: 4mm; }
"""



# ---------- 1차시 ----------
L1 = lesson(1, "곱을 끝까지 구하고 수직선에 찍어요", "".join([
    concept(f"□ {LT} 3.9 {X} 7.21", (
        side("먼저 어림해요. 3.9는 약 4, 7.21은 약 7이니까 곱은 <b>약 28</b>이에요.")
        + stages(
            stage(big(f"39 {X} 721 {EQ} 28119"), "① 자연수처럼 곱하기"),
            stage(big("28.119"), "② 소수점 아래<br>1 + 2 = 3자리"),
            stage(big(f"□ {LT} 28.119"), "③ □는 28.119보다<br>작아야 해요"),
        )
        + stages(stage(below_line(25, 30, F("28.119"), "28.119"), "28.119보다 작은 자연수 중 가장 큰 수 = 28"))
        + side("곱이 딱 자연수로 나올 때도 조심해요. □ < 1.25 × 8 = 10 이면 10은 10보다 작지 않아서 못 들어가요. 답은 <b>9</b>예요.")
    )),
    rule("① 곱을 끝까지 구하기(반올림 X) ② 수직선에 찍기 ③ □ &lt; 곱 → 곱 <b>바로 왼쪽</b> 자연수&emsp;□ &gt; 곱 → 곱 <b>바로 오른쪽</b> 자연수"),
    careful("오답노트 17번에서 서인이는 곱 28.119를 맞게 구했어요. 마지막에 28.119를 29처럼 올리면 □ 안에 못 들어가요. "
            "29 &lt; 28.119가 맞는지 거꾸로 넣어 보면 바로 알 수 있어요."),
]), [
    f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구하세요.{eqbox(f'{BOX} {LT} 5.2 {X} 3.4')}{ans()}",
    f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구하세요.{eqbox(f'{BOX} {LT} 2.5 {X} 6.4')}{ans()}",
    f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구하세요.{eqbox(f'{BOX} {LT} 3.15 {X} 4')}{ans()}",
    f"□ 안에 들어갈 수 있는 자연수는 모두 몇 개인가요?{eqbox(f'{BOX} {LT} 1.6 {X} 3.5')}{ans('개')}",
])

# ---------- 2차시 ----------
L2 = lesson(2, "몇 시간 몇 분 → 몇.몇 시간", "".join([
    concept("2시간 30분은 몇 시간일까?", (
        side("1시간은 <b>60분</b>이에요. 1시간 막대를 10칸으로 나누면 한 칸은 6분, 곧 <b>0.1시간</b>이에요. "
             "30분은 5칸이니까 0.5시간이에요.")
        + stages(stage(hour_svg(2, 30), "2시간 30분 = 2.5시간"))
        + '<table class="tbl"><tr><th>분</th><td>6분</td><td>12분</td><td>15분</td><td>30분</td><td>45분</td></tr>'
          '<tr><th>시간</th><td>0.1시간</td><td>0.2시간</td><td>0.25시간</td><td>0.5시간</td><td>0.75시간</td></tr></table>'
        + stages(
            stage(big("2.5시간"), "① 시간을 소수로"),
            stage(big(f"150 {X} 2.5"), "② 1시간에 가는 거리<br>× 시간"),
            stage(big("375 km"), "③ 2시간 300 km<br>+ 30분 75 km"),
        )
    )),
    rule(f"분 → 시간: 분 ÷ 60 (30분 = 0.5, 15분 = 0.25, 45분 = 0.75)&emsp;&emsp;간 거리 = 1시간에 가는 거리 {X} 걸린 시간"),
    careful("오답노트 19번에서 서인이 답은 330 km(= 150 × 2.2)였어요. 2시간 30분을 <b>2.3시간이나 2.2시간으로 쓰면 안 돼요.</b> "
            "분은 100이 아니라 60이 모여 1시간이 돼요. 답이 2시간(300 km)과 3시간(450 km) 사이 한가운데쯤인지 확인해요."),
]), [
    f"1시간 30분은 몇 시간인지 소수로 나타내세요.{ans('시간')}",
    f"3시간 45분은 몇 시간인지 소수로 나타내세요.{ans('시간')}",
    f"1시간에 70 km를 가는 버스가 같은 빠르기로 1시간 30분 동안 간 거리는 몇 km인가요?{ans('km')}",
    f"1시간에 3.6 km를 걷는 사람이 같은 빠르기로 2시간 15분 동안 걸은 거리는 몇 km인가요?{ans('km')}",
])

# ---------- 3차시 ----------
L3 = lesson(3, "튈 때마다 0.6배, 또 0.6배", "".join([
    concept("2 m에서 떨어뜨린 공(0.6배씩 튀어 올라요)", (
        side("공은 떨어진 높이의 0.6배만큼 튀어 올라요. 첫 번째로 튄 높이에서 <b>다시</b> 떨어지니까, 두 번째는 첫 번째 높이의 0.6배예요.")
        + stages(stage(bounce_svg(["2 m", "1.2 m", "0.72 m"], 1.15), "튈 때마다 높이가 낮아져요"))
        + stages(
            stage(big(f"2 {X} 0.6 {EQ} 1.2"), "① 첫 번째 높이"),
            stage(big(f"1.2 {X} 0.6 {EQ} 0.72"), "② 두 번째 높이"),
        )
        + side(f"한 식으로 쓰면 <b>2 {X} 0.6 {X} 0.6 = 0.72</b>예요. 세 번째라면 0.6을 세 번 곱해요.")
    )),
    rule(f"N번째 높이 = 처음 높이 {X} 0.6을 <b>N번</b>&emsp;&emsp;1보다 작은 수를 곱할수록 작아져요"),
    careful("오답노트 20번에서 서인이는 200 × 0.6 = 120 cm, 곧 첫 번째 높이 1.2 m에서 멈췄어요. "
            "문제가 '몇 번째'를 묻는지 밑줄 긋고, 그 횟수만큼 곱했는지 세어 봐요."),
]), [
    f"떨어진 높이의 0.5배만큼 튀어 오르는 공을 6 m 높이에서 떨어뜨렸습니다. 첫 번째로 튀어 오른 높이는 몇 m인가요?{ans('m')}",
    f"1번 공이 두 번째로 튀어 오른 높이는 몇 m인가요?{ans('m')}",
    f"떨어진 높이의 0.3배만큼 튀어 오르는 공을 10 m 높이에서 떨어뜨렸습니다. 두 번째로 튀어 오른 높이는 몇 m인가요?{ans('m')}",
    f"민우는 책을 첫날 20쪽 읽고, 다음 날부터는 전날의 1.5배만큼 읽었습니다. 셋째 날에 읽은 책은 몇 쪽인가요?{ans('쪽')}",
])


ANS = [
    (1, ["1. 17 (곱 17.68)", "2. 15 (곱 16, 16은 안 돼요)", "3. 12 (곱 12.6)", "4. 5개 (곱 5.6 → 1, 2, 3, 4, 5)"]),
    (2, ["1. 1.5시간", "2. 3.75시간", "3. 105 km (70 × 1.5)", "4. 8.1 km (3.6 × 2.25)"]),
    (3, ["1. 3 m (6 × 0.5)", "2. 1.5 m (3 × 0.5)", "3. 0.9 m (10 × 0.3 × 0.3)", "4. 45쪽 (20 × 1.5 × 1.5)"]),
]


def verify():
    check()
    f = F
    assert biggest_below(f("5.2") * f("3.4")) == 17 and f("5.2") * f("3.4") == f("17.68")
    assert biggest_below(f("2.5") * f("6.4")) == 15 and biggest_below(f("3.15") * 4) == 12
    assert len([k for k in range(1, 99) if k < f("1.6") * f("3.5")]) == 5
    assert 70 * f("1.5") == 105 and f("3.6") * f("2.25") == f("8.1")
    assert 6 * f("0.5") == 3 and 6 * f("0.5") ** 2 == f("1.5") and 10 * f("0.3") ** 2 == f("0.9")
    assert 20 * f("1.5") ** 2 == 45


LESSONS = [L1, L2, L3]


def main():
    verify()
    toc = "".join(f'<tr><td class="n">{n}차시</td><td>{t}</td><td class="l">오답노트 {linked_of(n)}</td></tr>'
                  for n, t in TYPES.items())
    cover = (
        '<section class="cover"><div class="t1">2026년 11월 20일 학습지 오답노트와 함께 보는</div>'
        '<div class="t2">소수의 곱셈 활용 차근차근</div>'
        '<div class="t3"><span>수학 5-2 · 4. 소수의 곱셈</span><span>이름<span class="f"></span></span></div>'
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
            f'<title>소수의 곱셈 워크북 1120</title><style>{CSS}</style></head><body>{cover}{"".join(LESSONS)}{answers}</body></html>')
    with open("workbook.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
