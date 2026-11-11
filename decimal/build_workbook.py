"""워크북: 오답노트 10문제의 개념을 6차시로 쉽게 익힌다(차시마다 개념 쪽 + 연습 쪽).

python3 build_workbook.py  ->  workbook.html
node ../render_pdf.js workbook.html workbook.pdf
"""

from fractions import Fraction as F

from common import X, D, EQ, M, P, LT, BOX, BASE_CSS, cards, rect_svg, check

G = "#1d6b4f"


# ---------- 그림 ----------
def stages(*items):
    return '<div class="stages">' + '<div class="arr">→</div>'.join(items) + "</div>"


def pair(*items):
    return '<div class="stages" style="gap: 16mm">' + "".join(items) + "</div>"


def stage(inner, caption):
    return f'<div class="stage">{inner}<div class="cap">{caption}</div></div>'


def time_bar(total, parts, unit, labels, width=300, shade=1):
    """total(분/초)을 parts칸으로 나눈 막대. shade칸만큼 색칠. 아래에 labels."""
    x0, y, h = 15, 10, 26
    w = width - 30
    step = w / parts
    s = [f'<svg viewBox="0 0 {width} 78" width="{width}" height="78">']
    for i in range(parts):
        fill = "#d6ebe0" if i < shade else "#fff"
        s.append(f'<rect x="{x0 + i * step}" y="{y}" width="{step}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1.2"/>')
        s.append(f'<text x="{x0 + (i + 0.5) * step}" y="{y + 18}" font-size="12" text-anchor="middle">{total // parts}{unit}</text>')
    for i, lab in enumerate(labels):
        x = x0 + i * step
        s.append(f'<line x1="{x}" y1="{y + h}" x2="{x}" y2="{y + h + 6}" stroke="#000" stroke-width="1.2"/>')
        s.append(f'<text x="{x}" y="{y + h + 22}" font-size="12.5" text-anchor="middle" fill="{G}">{lab}</text>')
    s.append("</svg>")
    return "".join(s)


def vmul(top, bottom, rows, result, note=""):
    """세로셈 표. 오른쪽 정렬, 한 글자 한 칸."""
    lines = [("", top), (X, bottom)] + [("", r) for r in rows] + [("", result)]
    width = max(len(t) for _, t in lines) + 1
    out = ['<table class="vm">']
    for idx, (op, txt) in enumerate(lines):
        cells = [""] * (width - len(txt)) + list(txt)
        cells[0] = op if op else cells[0]
        cls = ""
        if idx == 1 or (rows and idx == 1 + len(rows)):
            cls = ' class="ul"'
        out.append(f"<tr{cls}>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    out.append("</table>")
    return "".join(out) + (f'<div class="cap">{note}</div>' if note else "")


def add_table(rows, op, result, hi=None, wrong=False):
    """덧셈 세로셈. rows는 오른쪽 끝을 맞춘 글자열(빈칸 포함). hi = 둘째 줄에서 강조할 칸(앞에서부터)."""
    width = max(len(r) for r in rows + [result]) + 1
    out = [f'<table class="vm{" wrong" if wrong else ""}">']
    for idx, r in enumerate(rows + [result]):
        cells = [""] * (width - len(r)) + list(r)
        if idx == 1:
            cells[0] = op
        tds = []
        for j, c in enumerate(cells):
            mark = idx == 1 and c.strip() and j != 0
            tds.append(f'<td class="{"hi" if mark else ""}">{c.strip()}</td>')
        cls = ' class="ul"' if idx == len(rows) - 1 else ""
        out.append(f"<tr{cls}>" + "".join(tds) + "</tr>")
    out.append("</table>")
    return "".join(out)


def decimal_line(lo, hi, mark, label, width=330):
    """lo~hi 자연수 수직선(0.1 눈금), mark 위치에 점."""
    x0, x1, y = 20, width - 20, 22
    step = (x1 - x0) / (hi - lo)
    s = [f'<svg viewBox="0 0 {width} 66" width="{width}" height="66">',
         f'<line x1="5" y1="{y}" x2="{width - 5}" y2="{y}" stroke="#000" stroke-width="1.3"/>']
    for k in range((hi - lo) * 10 + 1):
        x = x0 + k * step / 10
        big = k % 10 == 0
        s.append(f'<line x1="{x}" y1="{y - (7 if big else 3.5)}" x2="{x}" y2="{y + (7 if big else 3.5)}" stroke="#000" stroke-width="{1.3 if big else 0.8}"/>')
        if big:
            s.append(f'<text x="{x}" y="{y + 24}" font-size="14" text-anchor="middle" font-weight="bold">{lo + k // 10}</text>')
    mx = x0 + (mark - lo) * step
    s.append(f'<circle cx="{mx}" cy="{y}" r="4.5" fill="#c0392b"/>')
    s.append(f'<text x="{mx}" y="{y - 10}" font-size="12" text-anchor="middle" fill="#c0392b">{label}</text>')
    nx = x0 + (int(mark) + 1 - lo) * step
    s.append(f'<circle cx="{nx}" cy="{y}" r="9" fill="none" stroke="{G}" stroke-width="2"/>')
    s.append("</svg>")
    return "".join(s)


def slots(a="", b="", note=""):
    cell = lambda v: f'<span class="slot">{v}</span>'
    return f'<span class="slots">{cell(a)}<b class="dot">.</b>{cell(b)}</span>'


def arrows(start, op_fwd, end, op_back):
    """start --op_fwd--> end, 아래로 end --op_back--> start."""
    W = 300
    return (
        f'<svg viewBox="0 0 {W} 92" width="{W}" height="92">'
        '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
        f'<path d="M0,0 L8,4 L0,8 z" fill="{G}"/></marker>'
        '<marker id="ah2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
        '<path d="M0,0 L8,4 L0,8 z" fill="#c0392b"/></marker></defs>'
        f'<rect x="10" y="30" width="60" height="32" fill="#fff" stroke="#000" stroke-width="1.3"/>'
        f'<text x="40" y="52" font-size="15" text-anchor="middle">{start}</text>'
        f'<rect x="230" y="30" width="60" height="32" fill="#fff" stroke="#000" stroke-width="1.3"/>'
        f'<text x="260" y="52" font-size="15" text-anchor="middle">{end}</text>'
        f'<path d="M75,34 Q150,0 225,34" fill="none" stroke="{G}" stroke-width="2" marker-end="url(#ah)"/>'
        f'<text x="150" y="16" font-size="14" text-anchor="middle" fill="{G}">{op_fwd}</text>'
        f'<path d="M225,60 Q150,94 75,60" fill="none" stroke="#c0392b" stroke-width="2" marker-end="url(#ah2)"/>'
        f'<text x="150" y="90" font-size="14" text-anchor="middle" fill="#c0392b">{op_back}</text>'
        "</svg>"
    )


# ---------- 블록 ----------
def lesson(no, title, sub, linked, concept_body, practice_qs, cols=2):
    head = (f'<div class="lh"><span class="ln">{no}차시</span>'
            f'<div><div class="lt">{title}</div><div class="ls">수학 · {sub}</div></div>'
            f'<span class="linked">오답노트 {linked}</span></div>')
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


def eq(t):
    return f"<div class='eqbox'>{t}</div>"


# ---------- 1차시 ----------
L1 = lesson(1, "시간을 소수로 바꾸기", "15분은 0.25시간", "11번, 12번", "".join([
    concept("1시간을 막대로 그려 봐요", (
        side("1시간은 60분이에요. 60분짜리 막대를 똑같이 <b>4칸</b>으로 나누면 한 칸이 15분이에요. "
             "그래서 15분은 1시간의 4칸 중 1칸, 곧 <b>0.25시간</b>이에요.")
        + stages(
            stage(time_bar(60, 4, "분", ["0", "", "", "", "1시간"], 260, shade=1), "① 15분 = 4칸 중 1칸"),
            stage(time_bar(60, 4, "분", ["0", "0.25", "0.5", "0.75", "1"], 260, shade=1), "② 15분 = 0.25시간"),
        )
        + side("1분은 60초예요. 60초 막대를 똑같이 <b>2칸</b>으로 나누면 한 칸이 30초니까 30초는 <b>0.5분</b>이에요.")
        + stages(stage(time_bar(60, 2, "초", ["0", "0.5", "1분"], 220, shade=1), "30초 = 2칸 중 1칸 = 0.5분"))
        + '<table class="tbl"><tr><th>분</th><td>6분</td><td>15분</td><td>30분</td><td>45분</td></tr>'
          '<tr><th>시간</th><td>0.1시간</td><td>0.25시간</td><td>0.5시간</td><td>0.75시간</td></tr></table>'
    )),
    rule("시간 = 분 ÷ 60. <b>2시간 15분 = 2 + 0.25 = 2.25시간</b>, <b>5분 30초 = 5 + 0.5 = 5.5분</b>"),
    careful("15분은 0.15시간이 아니에요. 오답노트 11번에서 2시간 15분을 <b>2.5시간</b>으로 계산했어요. "
            "막대를 떠올리면 15분은 반(0.5)이 아니라 4칸 중 1칸(0.25)이에요."),
    concept("이렇게 풀어요 · 걸은 거리", side(
        f"한 시간에 3.7 km를 걸으면, 2.25시간 동안 걸은 거리는 <b>3.7 {X} 2.25</b>예요. "
        f"<br>37 {X} 225 = 8325 → 소수점 아래 1 + 2 = 3자리 → <b>8.325 km</b>")),
]), [
    f"45분은 몇 시간인지 소수로 쓰세요.{ans('시간')}",
    f"1시간 30분은 몇 시간인지 소수로 쓰세요.{ans('시간')}",
    f"3분 15초는 몇 분인지 소수로 쓰세요.{ans('분')}",
    f"2시간 45분은 몇 시간인지 소수로 쓰세요.{ans('시간')}",
    f"한 시간에 4 km를 걷는 사람이 같은 빠르기로 1시간 15분 동안 걸은 거리는 몇 km일까요?{ans('km')}",
    f"1분에 2 L씩 물이 나오는 수도꼭지 2개를 동시에 틀어 2분 30초 동안 받은 물은 몇 L일까요?{ans('L')}",
])

# ---------- 2차시 ----------
L2 = lesson(2, "(소수)×(소수) 세로셈", "자리를 맞춰 더해요", "14번", "".join([
    concept("3.5 × 2.38을 차근차근", (
        side("소수의 곱셈은 먼저 <b>소수점을 떼고</b> 자연수처럼 곱한 다음, 마지막에 소수점을 찍어요.")
        + stages(
            stage(vmul("238", "35", ["1190", "714 "], "8330"), "① 238 × 35<br>714는 한 칸 왼쪽"),
            stage('<div class="bignum">8330</div>', "② 자연수 곱 8330"),
            stage('<div class="bignum">8.330</div>', "③ 소수점 아래 1 + 2 = 3자리<br>→ 8.33"),
        )
        + side(f"3.5는 소수점 아래 <b>1자리</b>, 2.38은 <b>2자리</b>예요. 곱은 소수점 아래 <b>1 + 2 = 3자리</b>가 돼요.")
        + side(f"어림으로 확인해요: 3.5는 약 4, 2.38은 약 2니까 곱은 약 4 {X} 2 = 8이에요. 8.33은 8에 가까우니 알맞아요.")
    )),
    rule("① 소수점 떼고 곱하기 ② 둘째 줄은 <b>한 칸 왼쪽</b> ③ 자리 맞춰 더하기 ④ 소수점 아래 자리 수만큼 소수점 찍기"),
    careful("오답노트 14번은 8.63으로 썼어요. 1190과 714를 더할 때 자리가 어긋났어요. "
            "714 밑에 빈칸에 <b>0을 써 넣고(7140)</b> 더하면 실수가 줄어요."),
]), [
    f"1.24 {X} 2.5를 세로셈으로 계산하세요.{ans()}",
    f"3.6 {X} 1.45를 세로셈으로 계산하세요.{ans()}",
    f"4.07 {X} 0.8을 세로셈으로 계산하세요.{ans()}",
    f"0.36 {X} 2.5를 세로셈으로 계산하세요.{ans()}",
    "직사각형의 넓이를 구하세요.<div class='fig'>" + rect_svg("2.5 cm", "1.36 cm", 120, 60, 0.9) + "</div>" + ans("cm²"),
    "직사각형의 넓이를 구하세요.<div class='fig'>" + rect_svg("4.8 cm", "2.15 cm", 120, 60, 0.9) + "</div>" + ans("cm²"),
])

# ---------- 3차시 ----------
L3 = lesson(3, "곱보다 큰 가장 작은 자연수", "끝까지 곱하고 수직선에서 찾아요", "20번", "".join([
    concept(f"3.76 {X} 1.85 {LT} □", (
        side("□에 들어갈 수를 찾으려면 먼저 왼쪽 곱을 <b>끝까지</b> 구해야 해요.")
        + stages(
            stage(vmul("376", "185", ["1880", "3008 ", "376  "], "69560"), "① 376 × 185 = 69560"),
            stage('<div class="bignum">6.956</div>', "② 소수점 아래 2 + 2 = 4자리<br>6.9560 = 6.956"),
        )
        + side("6.956을 수직선에 찍어 봐요. □는 6.956보다 커야 하니까 <b>오른쪽</b>을 봐요. "
               "오른쪽에서 처음 만나는 자연수는 <b>7</b>이에요.")
        + stages(stage(decimal_line(5, 8, 6.956, "6.956", 330), "6.956 바로 오른쪽 자연수 = 7"))
    )),
    rule("□ <b>보다 큰</b> 가장 작은 자연수 → 곱 바로 <b>오른쪽</b> 자연수&emsp;&emsp;□ <b>보다 작은</b> 가장 큰 자연수 → 곱 바로 <b>왼쪽</b> 자연수"),
    careful("오답노트 20번은 세로셈을 쓰다 멈췄어요. 6은 6.956보다 작아서 답이 아니에요. "
            "곱이 6처럼 자연수로 딱 나오면 6은 '6보다 큰'에 들어가지 않으니 답은 7이에요."),
]), [
    f"□ 안에 들어갈 수 있는 가장 작은 자연수를 구하세요.{eq(f'1.5 {X} 2.3 {LT} {BOX}')}{ans()}",
    f"□ 안에 들어갈 수 있는 가장 작은 자연수를 구하세요.{eq(f'2.4 {X} 2.5 {LT} {BOX}')}{ans()}",
    f"□ 안에 들어갈 수 있는 가장 작은 자연수를 구하세요.{eq(f'4.6 {X} 1.25 {LT} {BOX}')}{ans()}",
    f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구하세요.{eq(f'{BOX} {LT} 3.2 {X} 2.15')}{ans()}",
], cols=1)

# ---------- 4차시 ----------
L4 = lesson(4, "수 카드로 소수 만들기", "큰 카드부터 왼쪽에", "15번, 16번", "".join([
    concept("카드를 □.□ 자리에 놓아 봐요", (
        side("소수 한 자리 수는 <b>□.□</b> 모양이에요. 카드 두 장을 골라 두 칸에 놓아요.")
        + stages(
            stage(cards([(3, 'red'), (9, 'blue'), (5, 'pink')], "1.4em"), "① 카드 세 장"),
            stage(slots("9", "5"), "② 가장 큰 9는 일의 자리,<br>다음 5는 소수 첫째 자리"),
            stage(cards([(3, 'red')], "1.4em"), "③ 남은 카드 3이<br>'나머지 수'"),
            stage(f'<div class="bignum">9.5 {X} 3</div>', "④ = 28.5"),
        )
        + side("가장 <b>작은</b> 수를 만들 때는 반대로 가장 작은 카드를 일의 자리에 놓아요. "
               "3, 9, 5로 만든 가장 작은 수는 3.5이고 나머지 수는 9예요.")
    )),
    rule("가장 큰 수: 큰 카드부터 왼쪽에. 가장 작은 수: 작은 카드부터 왼쪽에. '나머지 수'는 <b>쓰지 않은 카드</b>"),
    careful("오답노트 15번, 16번은 빈칸이었어요. 어려워 보이면 □.□ 두 칸을 그려 놓고 카드를 하나씩 넣어 보세요. "
            "16번(5, 8, 4)은 8.5 × 4 = 34예요."),
]), [
    f"수 카드 {cards([(2, 'red'), (6, 'blue'), (4, 'green')])} 중 2장으로 만들 수 있는 소수 한 자리 수를 모두 쓰세요."
    + '<div class="wans">( ' + '<span class="u" style="width:110mm"></span> )</div>',
    f"수 카드 {cards([(7, 'orange'), (1, 'blue'), (5, 'pink')])} 중 2장으로 만든 가장 큰 소수 한 자리 수와 나머지 수의 곱을 구하세요.{ans()}",
    f"수 카드 {cards([(4, 'green'), (8, 'red'), (2, 'blue')])} 중 2장으로 만든 <u>가장 작은</u> 소수 한 자리 수와 나머지 수의 곱을 구하세요.{ans()}",
    f"수 카드 {cards([(6, 'pink'), (3, 'orange'), (9, 'green')])} 중 2장으로 만든 가장 큰 소수 한 자리 수와 나머지 수의 곱을 구하세요.{ans()}",
], cols=1)

# ---------- 5차시 ----------
L5 = lesson(5, "곱셈과 나눗셈의 관계로 □ 구하기", "거꾸로 곱해요", "17번, 18번", "".join([
    concept("사탕으로 생각해 봐요", (
        side(f"사탕 12개를 3명에게 똑같이 나누면 4개씩이에요(12 {D} 3 = 4). 거꾸로 4개씩 3명이면 12개예요(4 {X} 3 = 12). "
             "나눗셈은 <b>곱셈으로 되돌릴</b> 수 있어요.")
        + stages(stage(arrows("□", "÷ 15", "0.6", "× 15"), "□를 15로 나누면 0.6 → 0.6에 15를 곱하면 □"))
        + stages(
            stage(f'<div class="bignum">{BOX} {D} 15 {EQ} 0.6</div>', "① 나눗셈"),
            stage(f'<div class="bignum">{BOX} {EQ} 0.6 {X} 15</div>', "② 곱셈으로 바꾸기"),
            stage(f'<div class="bignum">{BOX} {EQ} 9</div>', "③ 9 ÷ 15 = 0.6 확인"),
        )
    )),
    rule(f"□ {D} 가 = 나 &emsp;→&emsp; □ = 나 {X} 가.&emsp;답을 찾으면 <b>□ 자리에 넣어 확인</b>해요."),
    careful("오답노트 17번은 0.6 ÷ 15를 해서 0.04가 나왔어요. 0.04 ÷ 15는 0.6이 되지 않아요. "
            "18번(□ ÷ 3.7 = 1.1)은 몫이 1보다 크니까 □는 3.7보다 커야 해요. 답은 1.1 × 3.7 = 4.07이에요."),
]), [
    f"빈칸에 알맞은 수를 구하세요.{eq(f'{BOX} {D} 4 {EQ} 0.8')}{ans()}",
    f"빈칸에 알맞은 수를 구하세요.{eq(f'{BOX} {D} 20 {EQ} 0.35')}{ans()}",
    f"빈칸에 알맞은 수를 구하세요.{eq(f'{BOX} {D} 2.5 {EQ} 1.2')}{ans()}",
    f"빈칸에 알맞은 수를 구하세요.{eq(f'{BOX} {D} 1.6 {EQ} 2.5')}{ans()}",
], cols=1)

# ---------- 6차시 ----------
L6 = lesson(6, "약속 기호 계산", "자리에 넣고, 곱하고, 더하거나 빼요", "21번, 22번", "".join([
    concept("가♣나 = 가 × 나 − 5", (
        side("약속은 <b>계산 순서표</b>예요. 가 자리와 나 자리에 수를 넣기만 하면 돼요.")
        + stages(
            stage('<div class="bignum"><span class="ga">7</span>♣<span class="na">1.96</span></div>', "① 가 = 7, 나 = 1.96"),
            stage(f'<div class="bignum"><span class="ga">7</span> {X} <span class="na">1.96</span> {M} 5</div>', "② 약속대로 바꿔 쓰기"),
            stage(f'<div class="bignum">13.72 {M} 5</div>', "③ 곱셈 먼저"),
            stage('<div class="bignum">8.72</div>', "④ 마지막에 빼기"),
        )
        + side("소수와 자연수를 더하거나 뺄 때는 <b>소수점(일의 자리)</b>을 맞춰요.")
        + pair(
            stage(add_table(["13.08", "7   "], "+", "20.08", hi=3), "맞게: 7을 3 밑에 → 20.08"),
            stage(add_table(["13.08", "7    "], "+", "83.08", hi=2, wrong=True), "틀리게: 7을 1 밑에 → 83.08"),
        )
    )),
    rule("① 가, 나 자리에 수 넣기 ② <b>곱셈 먼저</b> ③ 더하기·빼기는 <b>일의 자리를 맞춰서</b>"),
    careful("오답노트 21번(43.72), 22번(83.08)은 곱셈 13.72, 13.08까지 맞았어요. "
            "틀린 곳은 마지막 빼기·더하기예요. 22번은 7을 십의 자리 1 밑에 써서 83.08이 됐어요. 13.72 − 5 = <b>8.72</b>, 13.08 + 7 = <b>20.08</b>처럼 일의 자리끼리 맞춰요."),
]), [
    f"가◇나 = 가 {X} 나 {M} 2라고 약속할 때, 4◇1.5를 계산하세요.{ans()}",
    f"가●나 = 가 {X} 나 {P} 3이라고 약속할 때, 5●2.04를 계산하세요.{ans()}",
    f"가★나 = 가 {X} 나 {P} 가라고 약속할 때, 3★1.6을 계산하세요.{ans()}",
    f"가■나 = 가 {X} 나 {M} 나라고 약속할 때, 2.5■4를 계산하세요.{ans()}",
], cols=1)


ANS = [
    ("1차시 시간을 소수로 바꾸기", ["1. 0.75시간", "2. 1.5시간", "3. 3.25분", "4. 2.75시간",
                              f"5. 5 km (4 {X} 1.25)", f"6. 10 L (2 {X} 2 {X} 2.5)"]),
    ("2차시 (소수)×(소수) 세로셈", ["1. 3.1", "2. 5.22", "3. 3.256", "4. 0.9", f"5. 3.4 cm² (2.5 {X} 1.36)",
                               f"6. 10.32 cm² (4.8 {X} 2.15)"]),
    ("3차시 곱보다 큰 가장 작은 자연수", ["1. 4 (곱 3.45)", "2. 7 (곱 6, 6은 들어가지 않아요)", "3. 6 (곱 5.75)",
                                 "4. 6 (곱 6.88)"]),
    ("4차시 수 카드로 소수 만들기", ["1. 2.4, 2.6, 4.2, 4.6, 6.2, 6.4", f"2. 7.5 (7.5 {X} 1)", f"3. 19.2 (2.4 {X} 8)",
                               f"4. 28.8 (9.6 {X} 3)"]),
    ("5차시 곱셈과 나눗셈의 관계", [f"1. 3.2 (0.8 {X} 4)", f"2. 7 (0.35 {X} 20)", f"3. 3 (1.2 {X} 2.5)", f"4. 4 (2.5 {X} 1.6)"]),
    ("6차시 약속 기호 계산", [f"1. 4 (6 {M} 2)", f"2. 13.2 (10.2 {P} 3)", f"3. 7.8 (4.8 {P} 3)", f"4. 6 (10 {M} 4)"]),
]


def verify():
    check()
    assert F(45, 60) == F("0.75") and F(15, 60) == F("0.25")
    assert 4 * F("1.25") == 5 and 2 * 2 * F("2.5") == 10
    assert F("1.24") * F("2.5") == F("3.1") and F("3.6") * F("1.45") == F("5.22")
    assert F("4.07") * F("0.8") == F("3.256") and F("0.36") * F("2.5") == F("0.9")
    assert F("2.5") * F("1.36") == F("3.4") and F("4.8") * F("2.15") == F("10.32")
    assert F("1.5") * F("2.3") == F("3.45") and F("2.4") * F("2.5") == 6
    assert F("4.6") * F("1.25") == F("5.75") and F("3.2") * F("2.15") == F("6.88")
    assert F("7.5") * 1 == F("7.5") and F("2.4") * 8 == F("19.2") and F("9.6") * 3 == F("28.8")
    assert F("0.8") * 4 == F("3.2") and F("0.35") * 20 == 7 and F("1.2") * F("2.5") == 3 and F("2.5") * F("1.6") == 4
    assert 4 * F("1.5") - 2 == 4 and 5 * F("2.04") + 3 == F("13.2") and 3 * F("1.6") + 3 == F("7.8")
    assert F("2.5") * 4 - 4 == 6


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
table.toc td.l { width: 40mm; color: #777; font-size: 9.5pt; text-align: right; }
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
.stage svg text { font-family: 'Noto Sans CJK KR', sans-serif; }
.cap { font-size: 9.5pt; color: #333; line-height: 1.5; margin-top: 1mm; }
.stages .stage .cap { min-height: 3em; }
.arr { color: #1d6b4f; font-size: 14pt; margin-bottom: 11mm; }
.bignum { font-size: 15pt; padding: 2mm 3mm; }
.ga { border-bottom: 3px solid #e69500; padding: 0 1mm; }
.na { border-bottom: 3px solid #3f78b5; padding: 0 1mm; }
.slots { display: inline-flex; align-items: flex-end; gap: 1mm; font-size: 1.4em; }
.slot { display: inline-block; width: 1.6em; height: 1.6em; border: 2px dashed #555; text-align: center; line-height: 1.5em; font-weight: bold; }
.dot { font-size: 1.3em; line-height: 1; }
table.vm { border-collapse: collapse; margin: 0 auto; font-size: 14pt; font-variant-numeric: tabular-nums; }
table.vm td { width: 1.25em; height: 1.45em; text-align: center; padding: 0; }
table.vm tr.ul td { border-bottom: 1.5px solid #000; }
table.vm td.hi { color: #1d6b4f; font-weight: bold; }
table.vm.wrong td.hi { color: #c0392b; }
.rule { background: #d6ebe0; padding: 3mm 4mm; margin-bottom: 6mm; line-height: 1.9; }
.rt { display: inline-block; background: #1d6b4f; color: #fff; font-size: 9.5pt; font-weight: bold; padding: 0 2mm; margin-right: 3mm; }
.careful { background: #fff7e0; padding: 3mm 4mm; margin-bottom: 6mm; line-height: 1.9; }
.careful b:first-child { color: #9a6b00; }
.tbl { width: 100%; border-collapse: collapse; margin: 3mm 0 1mm; font-size: 10.5pt; }
.tbl th, .tbl td { border: 1px solid #999; padding: 1.8mm 2.5mm; text-align: center; }
.tbl th { background: #eef3f0; width: 16mm; }
.pt { font-weight: bold; color: #1d6b4f; font-size: 12pt; margin: 0 0 6mm; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; }
.grid2 > .dr { line-height: 2.1; margin-bottom: 30mm; break-inside: avoid; }
.grid1 > .dr { line-height: 2.1; margin-bottom: 34mm; break-inside: avoid; }
.qn { color: #1d6b4f; font-weight: bold; margin-right: 2mm; }
.fig { margin: 1mm 0 0 7mm; }
.wans { text-align: right; margin-top: 1mm; }
.u { display: inline-block; border-bottom: 1px solid #000; height: 1.3em; vertical-align: bottom; }
.dr .eqbox { margin-left: 7mm; }
.answers { break-before: page; }
.answers h2 { font-size: 16pt; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 2.5mm; margin: 0 0 4mm; }
.answers .cols { columns: 2; column-gap: 8mm; }
.ag { break-inside: avoid; margin-bottom: 11mm; }
.ag .h { font-weight: bold; color: #1d6b4f; margin-bottom: 1mm; }
.ag .items { line-height: 2.1; font-size: 10.5pt; padding-left: 4mm; }
"""

LESSONS = [L1, L2, L3, L4, L5, L6]
TOC = [
    (1, "시간을 소수로 바꾸기", "오답노트 11번, 12번"),
    (2, "(소수)×(소수) 세로셈", "오답노트 14번"),
    (3, "곱보다 큰 가장 작은 자연수", "오답노트 20번"),
    (4, "수 카드로 소수 만들기", "오답노트 15번, 16번"),
    (5, "곱셈과 나눗셈의 관계로 □ 구하기", "오답노트 17번, 18번"),
    (6, "약속 기호 계산", "오답노트 21번, 22번"),
]


def main():
    verify()
    toc = "".join(f'<tr><td class="n">{n}차시</td><td>{t}</td><td class="l">{l}</td></tr>' for n, t, l in TOC)
    cover = (
        '<section class="cover"><div class="t1">2026년 10월 27일 학습지 오답노트와 함께 보는</div>'
        '<div class="t2">소수의 곱셈 개념부터 차근차근</div>'
        '<div class="t3"><span>수학 5-2 · 4. 소수의 곱셈</span><span>이름<span class="f"></span></span></div>'
        '<div class="how"><b>이렇게 공부해요</b><br>'
        '① 차시마다 앞쪽은 <b>개념</b>, 뒤쪽은 <b>따라 해 봐요</b>예요. 그림을 먼저 보고 읽어요.<br>'
        '② <b>기억해요</b>를 가리고 말해 본 뒤, 맞았는지 확인해요.<br>'
        '③ <b>조심!</b>은 오답노트에서 틀린 바로 그 부분이에요.<br>'
        '④ 다 풀면 마지막 쪽에서 채점하고, 오답노트와 워크시트를 풀어 봐요.</div>'
        f'<table class="toc">{toc}</table></section>'
    )
    a = "".join(f'<div class="ag"><div class="h">{h}</div><div class="items">{"<br>".join(it)}</div></div>' for h, it in ANS)
    answers = f'<section class="answers"><h2>정답</h2><div class="cols">{a}</div></section>'
    html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            f'<title>소수의 곱셈 워크북</title><style>{CSS}</style></head><body>{cover}{"".join(LESSONS)}{answers}</body></html>')
    with open("workbook.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
