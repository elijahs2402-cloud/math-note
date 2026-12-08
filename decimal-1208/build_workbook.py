"""워크북: 11월 10일 오답 다시 풀기에서 ✓가 붙은 14문제의 개념을 7차시로 쉽게 익힌다(차시마다 개념 쪽 + 연습 쪽).

python3 build_workbook.py  ->  workbook.html
node ../render_pdf.js workbook.html workbook.pdf
"""

from fractions import Fraction as F

from common import X, D, EQ, M, P, LT, BOX, BASE_CSS, TYPES, PROBS, eqbox, memo_svg, square_svg, rect_svg, check

G = "#1d6b4f"


# ---------- 그림 ----------
def stages(*items):
    return '<div class="stages">' + '<div class="arr">→</div>'.join(items) + "</div>"


def stage(inner, caption):
    return f'<div class="stage">{inner}<div class="cap">{caption}</div></div>'


def laps_svg(full, half=True):
    """운동장 바퀴: 한 바퀴 = 원, 반 바퀴 = 반원."""
    r, gap = 22, 14
    n = full + (1 if half else 0)
    W = n * (2 * r + gap) + 10
    s = [f'<svg viewBox="0 0 {W} 78" width="{W}" height="78">']
    for i in range(n):
        cx = 5 + r + i * (2 * r + gap)
        if i < full:
            s.append(f'<circle cx="{cx}" cy="30" r="{r}" fill="#d6ebe0" stroke="{G}" stroke-width="2"/>')
            s.append(f'<text x="{cx}" y="35" font-size="13" text-anchor="middle">1</text>')
        else:
            s.append(f'<circle cx="{cx}" cy="30" r="{r}" fill="none" stroke="#bbb" stroke-width="1.2" stroke-dasharray="3,2"/>')
            s.append(f'<path d="M{cx - r},30 A{r},{r} 0 0,1 {cx + r},30 Z" fill="#fde3b0" stroke="#e69500" stroke-width="2"/>')
            s.append(f'<text x="{cx}" y="24" font-size="12" text-anchor="middle">0.5</text>')
    s.append(f'<text x="{W / 2}" y="72" font-size="12.5" text-anchor="middle" fill="{G}">{full}바퀴 반 = {full}.5바퀴</text>')
    s.append("</svg>")
    return "".join(s)


def bar_svg(total, parts, used, unit, width=300):
    """전체 막대를 parts칸으로 나누고 used칸 색칠(사용한 양)."""
    x0, y, h = 10, 12, 28
    w = width - 20
    step = w / parts
    s = [f'<svg viewBox="0 0 {width} 84" width="{width}" height="84">']
    for i in range(parts):
        fill = "#fde3b0" if i < used else "#d6ebe0"
        s.append(f'<rect x="{x0 + i * step}" y="{y}" width="{step}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1"/>')
    s.append(f'<text x="{x0 + used * step / 2}" y="{y + h + 18}" font-size="12" text-anchor="middle" fill="#9a6b00">마신 양(0.{used})</text>')
    s.append(f'<text x="{x0 + (used + parts) * step / 2}" y="{y + h + 18}" font-size="12" text-anchor="middle" fill="{G}">남은 양</text>')
    s.append(f'<text x="{width / 2}" y="{y + h + 38}" font-size="12" text-anchor="middle">전체 {total}{unit} = 10칸</text>')
    s.append("</svg>")
    return "".join(s)


def place_table(rows):
    """자리표: rows = [(곱하는 수, 숫자 문자열)]. 숫자 문자열은 '3.48' 같은 꼴."""
    heads = ["천", "백", "십", "일", "", "소수<br>첫째", "소수<br>둘째"]
    out = ['<table class="pv"><tr><th></th>' + "".join(f"<th>{h}</th>" for h in heads) + "</tr>"]
    for lab, num in rows:
        ip, _, fp = num.partition(".")
        cells = [""] * (4 - len(ip)) + list(ip) + ["." if fp else ""] + list(fp) + [""] * (2 - len(fp))
        out.append(f"<tr><th>{lab}</th>" + "".join(f'<td class="{"dt" if c == "." else ""}">{c}</td>' for c in cells) + "</tr>")
    out.append("</table>")
    return "".join(out)


def meter_svg(mark_cm, label, width=340):
    x0, x1, y = 20, width - 20, 26
    step = (x1 - x0) / 100
    s = [f'<svg viewBox="0 0 {width} 70" width="{width}" height="70">',
         f'<rect x="{x0}" y="{y - 8}" width="{x1 - x0}" height="16" fill="#fff6d6" stroke="#000" stroke-width="1"/>']
    for k in range(0, 101, 10):
        x = x0 + k * step
        s.append(f'<line x1="{x}" y1="{y - 8}" x2="{x}" y2="{y + 2}" stroke="#000" stroke-width="1"/>')
        s.append(f'<text x="{x}" y="{y + 22}" font-size="10.5" text-anchor="middle">{k}</text>')
    mx = x0 + mark_cm * step
    s.append(f'<circle cx="{mx}" cy="{y}" r="4.5" fill="#c0392b"/>')
    s.append(f'<text x="{mx}" y="{y - 12}" font-size="12" text-anchor="middle" fill="#c0392b">{label}</text>')
    s.append(f'<text x="{width / 2}" y="{y + 40}" font-size="11.5" text-anchor="middle" fill="{G}">1 m = 100 cm (눈금은 cm)</text>')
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


# ---------- 1차시 ----------
L1 = lesson(1, "한 번의 양 × 횟수", "".join([
    concept("운동장 문제를 한 칸씩 풀어 봐요", (
        side("문장제는 <b>한 번의 양</b>과 <b>몇 번</b>을 찾으면 곱셈 하나가 돼요. "
             "'4바퀴 반'은 바퀴 그림으로 보면 4바퀴와 반 바퀴, 곧 <b>4.5바퀴</b>예요.")
        + stages(stage(laps_svg(4), "반 바퀴 = 0.5바퀴"))
        + side("범호와 어머니 문제(오답노트 6번)를 차례대로 풀어요.")
        + stages(
            stage(big(f"171 {X} 4.5"), "① 한 사람 하루<br>= 769.5 m"),
            stage(big(f"{X} 2"), "② 두 사람<br>= 1539 m"),
            stage(big(f"{X} 28"), "③ 4주일 = 28일<br>= 43092 m"),
            stage(big("43.092 km"), "④ 1000 m = 1 km"),
        )
        + '<table class="tbl"><tr><th>바꿔요</th><td>1년 = 12달</td><td>1주일 = 7일</td><td>반 = 0.5</td><td>1000 m = 1 km</td></tr></table>'
    )),
    rule("① 한 번의 양 찾기 ② 몇 번인지 찾기(단위 바꾸기) ③ 곱하기 ④ 더할 것이 있으면 더하기(지금 길이 + 자란 길이)"),
    careful("오답노트 1번은 자란 길이 8.4 cm에 지금 길이 15 cm를 <b>더해야</b> 해요. "
            "7번에서 서인이는 '두 사람'의 × 2를 빠뜨리고, 10255 m를 102.55 km로 바꿨어요. "
            "m → km는 ÷ 1000, 소수점을 왼쪽으로 <b>3칸</b>이에요(10255 m = 10.255 km)."),
]), [
    f"한 달에 1.15 cm씩 자라는 식물은 1년 동안 몇 cm 자랄까요?{ans('cm')}",
    f"지금 키가 18 cm인 식물이 한 달에 0.65 cm씩 자랍니다. 1년 후 키는 몇 cm일까요?{ans('cm')}",
    f"15380 m는 몇 km일까요?{ans('km')}",
    f"두 사람이 매일 둘레 180 m인 운동장을 3바퀴 반씩 달립니다. 2주일 동안 두 사람이 달린 거리의 합은 몇 km일까요?{ans('km')}",
])

# ---------- 2차시 ----------
L2 = lesson(2, "'의'는 곱하기", "".join([
    concept("2.5 L의 0.3만큼 마시면?", (
        side(f"'2.5 L의 0.3만큼'은 2.5 L를 10칸으로 나눈 것 중 3칸이에요. 식으로는 <b>2.5 {X} 0.3</b>이에요. "
             "'0.4배'도 같아요. <b>'의'와 '배'는 곱하기</b>예요.")
        + stages(stage(bar_svg("2.5 ", 10, 3, "L", 320), "3칸 = 2.5 × 0.3 = 0.75 L"))
        + stages(
            stage(big(f"2.5 {X} 0.3 {EQ} 0.75"), "① 마신 양"),
            stage(big(f"2.5 {M} 0.75 {EQ} 1.75"), "② 남은 양 = 전체 − 마신 양"),
        )
        + side("행성 몸무게도 같아요. 화성에서 잰 몸무게가 지구의 0.38배면 42 kg인 사람은 "
               f"42 {X} 0.38 = 15.96 kg이에요. <b>1보다 작은 수를 곱하면 처음보다 작아져요.</b>")
    )),
    rule(f"가의 0.□만큼, 가의 0.□배 → 가 {X} 0.□&emsp;&emsp;남은 양 → 전체 {M} 쓴 양"),
    careful("오답노트 8번, 9번은 '남은' 양을 묻고 있어요. 마신 양(쓴 양)에서 멈추지 않아요. "
            "19번 화성 몸무게는 1보다 작은 0.38을 곱하니까 42 kg보다 <b>가벼워야</b> 해요."),
]), [
    f"3 m의 0.6배는 몇 m일까요?{ans('m')}",
    f"1.6 L의 0.25만큼은 몇 L일까요?{ans('L')}",
    f"감자 4.5 kg의 0.4만큼을 사용했습니다. 남은 감자는 몇 kg일까요?{ans('kg')}",
    f"화성에서 잰 몸무게는 지구에서 잰 몸무게의 약 0.38배입니다. 지구에서 45 kg인 사람은 화성에서 약 몇 kg일까요?{ans('kg')}",
])

# ---------- 3차시 ----------
L3 = lesson(3, "모두 계산하고 비교해요", "".join([
    concept(f"80 {X} 0.4, 75 {X} 0.5, 42 {X} 0.9", (
        side("곱하는 수가 다 달라서 눈으로만 보면 어느 곱이 큰지 알 수 없어요. <b>셋 다 계산한 뒤</b> 비교해요.")
        + '<table class="tbl"><tr><th>식</th><td>80 × 0.4</td><td>75 × 0.5</td><td>42 × 0.9</td></tr>'
          '<tr><th>곱</th><td><b>32</b> (가장 작음)</td><td>37.5</td><td><b>37.8</b> (가장 큼)</td></tr></table>'
        + side(f"가장 큰 곱 − 가장 작은 곱 = 37.8 {M} 32 = <b>5.8</b>")
        + side(f"자연수 {X} 0.5는 '반'이라 쉬워요. 75 {X} 0.5 = 75의 반 = 37.5. "
               f"자연수 {X} 0.1은 소수점을 왼쪽으로 1칸: 42 {X} 0.1 = 4.2, 그래서 42 {X} 0.9 = 4.2 {X} 9 = 37.8")
    )),
    rule("① 곱을 모두 구하기 ② 가장 큰 곱, 가장 작은 곱에 표시하기 ③ 큰 곱에서 작은 곱 빼기"),
    careful("오답노트 5번에서 서인이는 37.8 − 32를 처음에 0.58로 썼다가 고쳤어요. "
            "37.8 − 32.0처럼 <b>소수점을 맞춰</b> 쓰고 빼면 5.8이에요. 어림하면 38 − 32 = 6쯤이에요."),
]), [
    f"가장 큰 곱과 가장 작은 곱의 차를 구하세요.{eqbox(f'15 {X} 0.6&emsp;&emsp;22 {X} 0.4&emsp;&emsp;30 {X} 0.3')}{ans()}",
    f"가장 큰 곱과 가장 작은 곱의 차를 구하세요.{eqbox(f'64 {X} 0.5&emsp;&emsp;45 {X} 0.7&emsp;&emsp;38 {X} 0.8')}{ans()}",
    f"곱이 더 큰 쪽에 ○ 하세요.{eqbox(f'8 {X} 0.7&emsp;&emsp;(&emsp;&emsp;)&emsp;&emsp;&emsp;6 {X} 0.9&emsp;&emsp;(&emsp;&emsp;)')}",
    f"곱이 더 큰 쪽에 ○ 하세요.{eqbox(f'13 {X} 0.5&emsp;&emsp;(&emsp;&emsp;)&emsp;&emsp;&emsp;0.8 {X} 8&emsp;&emsp;(&emsp;&emsp;)')}",
])

# ---------- 4차시 ----------
L4 = lesson(4, "0의 개수만큼 소수점이 옮겨요", "".join([
    concept(f"3.48에 10, 100, 1000을 곱하면", (
        side("10을 곱할 때마다 숫자가 <b>한 자리씩 왼쪽(큰 자리)</b>으로 가요. 그래서 소수점은 오른쪽으로 한 칸씩 옮겨진 것처럼 보여요.")
        + stages(stage(place_table([(f"{X} 1", "3.48"), (f"{X} 10", "34.8"), (f"{X} 100", "348"), (f"{X} 1000", "3480")]),
                       "× 1000은 3칸. 자리가 모자라 0을 채워요 → 3480"))
        + side(f"소수끼리 곱할 때는 자연수로 곱한 뒤, <b>소수점 아래 자리 수를 더해서</b> 찍어요. "
               f"67 {X} 34 = 2278 → 6.7 {X} 0.034: 1 + 3 = 4자리 → <b>0.2278</b>")
        + side(f"곱셈은 순서를 바꿔도 곱이 같아요. 0.9 {X} 6.42 = 6.42 {X} <b>0.9</b>")
    )),
    rule(f"{X} 10, 100, 1000 → 소수점 오른쪽 1, 2, 3칸&emsp;&emsp;소수 {X} 소수 → 소수점 아래 자리 수 더하기"),
    careful("오답노트 12번에서 서인이는 0.48 × 0.7 = 3.36이라고 썼어요. 소수점 아래 자리를 2 + 1 = 3자리로 세야 해요. "
            "48 × 70 = 3360에 3자리를 바로 찍으면 3.360이 되는데, 70에 0이 있어서 틀린 거예요. "
            "48 × 7 = 336으로 생각하면 0.48 × 0.7 = <b>0.336</b>이에요. 어림(0.5 × 0.7 = 0.35쯤)으로 꼭 확인해요."),
]), [
    f"□ 안에 알맞은 수를 쓰세요.<div class='eqcol'>0.39 {X} 10 {EQ} {BOX}&emsp;&emsp;0.39 {X} 100 {EQ} {BOX}&emsp;&emsp;0.39 {X} 1000 {EQ} {BOX}</div>",
    f"64 {X} 30 {EQ} 1920을 이용하여 □ 안에 알맞은 수를 쓰세요.<div class='eqcol'>0.64 {X} 0.3 {EQ} {BOX}&emsp;&emsp;&emsp;6.4 {X} 3 {EQ} {BOX}</div>",
    f"28 {X} 15 {EQ} 420을 이용하여 □ 안에 알맞은 수를 쓰세요.<div class='eqcol'>2.8 {X} 1.5 {EQ} {BOX}&emsp;&emsp;&emsp;0.28 {X} 0.15 {EQ} {BOX}</div>",
    f"□ 안에 알맞은 수를 쓰세요.<div class='eqcol'>0.072 {X} {BOX} {EQ} 72&emsp;&emsp;&emsp;3.05 {X} {BOX} {EQ} 305</div>",
])

# ---------- 5차시 ----------
L5 = lesson(5, "m와 cm를 같은 단위로", "".join([
    concept("0.683 m와 67.2 cm, 어느 것이 길까?", (
        side("단위가 다르면 숫자만 보고 비교할 수 없어요. 1 m = 100 cm이니까 m를 cm로 바꿀 때는 <b>× 100</b>, "
             "소수점을 오른쪽으로 2칸 옮겨요.")
        + stages(stage(meter_svg(68.3, "0.683 m = 68.3 cm"), "1 m 자에서 0.683 m는 68.3 cm 자리"))
        + stages(
            stage(big("0.683 m"), "① m"),
            stage(big(f"0.683 {X} 100"), "② × 100"),
            stage(big("68.3 cm"), "③ 67.2 cm보다 길어요"),
        )
        + '<table class="tbl"><tr><th>m</th><td>0.5 m</td><td>0.865 m</td><td>1.2 m</td><td>0.07 m</td></tr>'
          '<tr><th>cm</th><td>50 cm</td><td>86.5 cm</td><td>120 cm</td><td>7 cm</td></tr></table>'
    )),
    rule("m → cm: × 100 (소수점 오른쪽 2칸)&emsp;&emsp;cm → m: ÷ 100 (소수점 왼쪽 2칸)&emsp;&emsp;1 kg = 1000 g, 1 km = 1000 m"),
    careful("오답노트 15번에서 0.865와 89.3을 그대로 비교하면 안 돼요. 0.865 m = 86.5 cm < 89.3 cm라서 <b>행복나무</b>가 더 커요."),
]), [
    f"0.84 m는 몇 cm일까요?{ans('cm')}",
    f"207 cm는 몇 m일까요?{ans('m')}",
    f"0.709 m와 70.8 cm 중 더 긴 것을 쓰세요.{ans()}",
    f"2.3 km는 몇 m일까요?{ans('m')}",
])

# ---------- 6차시 ----------
L6 = lesson(6, "가로 × 세로", "".join([
    concept("모눈 메모지의 넓이", (
        side("모눈 그림에서는 먼저 <b>한 칸이 몇 cm인지</b> 봐요. 0부터 5까지 10칸이니까 한 칸은 0.5 cm예요.")
        + stages(
            stage(memo_svg(8.5, 8.5, 150), "① 가로 17칸, 세로 17칸"),
            stage(big("17 × 0.5 = 8.5"), "② 한 변 = 8.5 cm"),
            stage(big(f"8.5 {X} 8.5"), "③ = 72.25 cm²"),
        )
        + side(f"정사각형은 네 변의 길이가 같아요. 한 변이 7.2 cm면 넓이 = 7.2 {X} 7.2 = 51.84 cm²")
    )),
    rule(f"직사각형 넓이 = 가로 {X} 세로&emsp;&emsp;정사각형 넓이 = 한 변 {X} 한 변&emsp;&emsp;모눈은 눈금으로 한 칸의 길이 확인"),
    careful("오답노트 21번은 칸 수 17을 그대로 쓰면 17 × 17 = 289가 돼요. 한 칸이 0.5 cm라서 길이는 <b>8.5 cm</b>예요."),
]), [
    f"한 변이 5.5 cm인 정사각형의 넓이를 구하세요.{ans('cm²')}",
    "직사각형의 넓이를 구하세요.<div class='fig'>" + rect_svg("7.5 cm", "2.4 cm", 130, 50, 0.9) + "</div>" + ans("cm²"),
    "메모지의 넓이를 구하세요.<div class='fig'>" + memo_svg(6.5, 3.5, 130, False) + "</div>" + ans("cm²"),
    f"한 변이 0.6 m인 정사각형 모양 타일의 넓이는 몇 m²일까요?{ans('m²')}",
], cols=2)

# ---------- 7차시 ----------
L7 = lesson(7, "곱을 수직선에 찍어요", "".join([
    concept(f"3.6 {X} 18 {LT} □ {LT} 27 {X} 2.53", (
        side("양쪽 곱을 먼저 끝까지 구해요. 3.6 × 18 = <b>64.8</b>, 27 × 2.53 = <b>68.31</b>")
        + stages(stage(range_line(63, 70, 64.8, 68.31, "64.8", "68.31"), "64.8과 68.31 사이 자연수 = 65, 66, 67, 68"))
        + side("한쪽만 있을 때(4.19 × 1.85 < □)는 곱 7.7515를 찍고 <b>바로 오른쪽</b> 자연수 8을 찾아요.")
        + stages(stage(range_line(6, 10, 7.7515, None, "7.7515", ""), "7.7515보다 큰 가장 작은 자연수 = 8"))
    )),
    rule("① 곱을 끝까지 구하기 ② 수직선에 찍기 ③ □보다 '큰' 쪽(오른쪽) 또는 사이에 있는 자연수 고르기"),
    careful("곱을 반올림하지 않아요. 51.8 < □ 이면 51은 들어가지 않고 52부터예요(오답노트 25번). "
            "곱이 딱 자연수(예: 30)로 나오면 그 수는 '30보다 큰'에 들어가지 않아요. "
            "23번 풀이에서는 4.19 × 1.85를 20.95로 계산했어요. 곱하기 전에 4 × 2 = 8쯤으로 <b>어림</b>해 두면 실수를 잡을 수 있어요."),
]), [
    f"□ 안에 들어갈 수 있는 가장 작은 자연수를 구하세요.{eqbox(f'3.4 {X} 1.5 {LT} {BOX}')}{ans()}",
    f"1부터 9까지의 자연수 중 □ 안에 들어갈 수 있는 가장 작은 수를 구하세요.{eqbox(f'2.5 {X} 0.8 {LT} {BOX}')}{ans()}",
    f"□ 안에 들어갈 수 있는 자연수를 모두 구하세요.{eqbox(f'1.5 {X} 22 {LT} {BOX} {LT} 4.2 {X} 8.5')}{ans()}",
    f"□ 안에 들어갈 수 있는 자연수를 모두 구하세요.{eqbox(f'2.4 {X} 5 {LT} {BOX} {LT} 3.5 {X} 4.1')}{ans()}",
])

ANS = [
    (1, ["1. 13.8 cm (1.15 × 12)", "2. 25.8 cm (18 + 0.65 × 12)", "3. 15.38 km", "4. 17.64 km (180 × 3.5 × 2 × 14 = 17640 m)"]),
    (2, ["1. 1.8 m", "2. 0.4 L", "3. 2.7 kg (4.5 − 1.8)", "4. 약 17.1 kg (45 × 0.38)"]),
    (3, ["1. 0.2 (9, 8.8, 9 → 9 − 8.8)", "2. 1.6 (32, 31.5, 30.4 → 32 − 30.4)", "3. 8 × 0.7 (5.6 > 5.4)", "4. 13 × 0.5 (6.5 > 6.4)"]),
    (4, ["1. 3.9, 39, 390", "2. 0.192, 19.2", "3. 4.2, 0.042", "4. 1000, 100"]),
    (5, ["1. 84 cm", "2. 2.07 m", "3. 0.709 m (= 70.9 cm)", "4. 2300 m"]),
    (6, ["1. 30.25 cm²", "2. 18 cm² (7.5 × 2.4)", "3. 22.75 cm² (6.5 × 3.5)", "4. 0.36 m²"]),
    (7, ["1. 6 (곱 5.1)", "2. 3 (곱이 딱 2라서 2는 안 돼요)", "3. 34, 35 (33 < □ < 35.7)", "4. 13, 14 (12 < □ < 14.35)"]),
]

def verify():
    check()
    f = F
    assert f("1.15") * 12 == f("13.8") and 18 + f("0.65") * 12 == f("25.8")
    assert f(15380, 1000) == f("15.38") and 180 * f("3.5") * 2 * 14 == 17640
    assert 3 * f("0.6") == f("1.8") and f("1.6") * f("0.25") == f("0.4")
    assert f("4.5") - f("4.5") * f("0.4") == f("2.7") and 45 * f("0.38") == f("17.1")
    a = [15 * f("0.6"), 22 * f("0.4"), 30 * f("0.3")]
    assert max(a) - min(a) == f("0.2")
    a = [64 * f("0.5"), 45 * f("0.7"), 38 * f("0.8")]
    assert max(a) - min(a) == f("1.6")
    assert 8 * f("0.7") > 6 * f("0.9") and 13 * f("0.5") > f("0.8") * 8
    assert f("0.39") * 1000 == 390 and 64 * 30 == 1920 and f("0.64") * f("0.3") == f("0.192") and f("6.4") * 3 == f("19.2")
    assert 28 * 15 == 420 and f("2.8") * f("1.5") == f("4.2") and f("0.28") * f("0.15") == f("0.042")
    assert f("0.072") * 1000 == 72 and f("3.05") * 100 == 305
    assert f("0.709") * 100 > f("70.8")
    assert f("5.5") ** 2 == f("30.25") and f("7.5") * f("2.4") == 18 and f("6.5") * f("3.5") == f("22.75")
    assert f("0.6") ** 2 == f("0.36")
    assert f("3.4") * f("1.5") == f("5.1") and f("2.5") * f("0.8") == 2
    assert [k for k in range(99) if f("1.5") * 22 < k < f("4.2") * f("8.5")] == [34, 35]
    assert [k for k in range(99) if f("2.4") * 5 < k < f("3.5") * f("4.1")] == [13, 14]
    assert f("3.6") * 18 == f("64.8") and 27 * f("2.53") == f("68.31")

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

LESSONS = [L1, L2, L3, L4, L5, L6, L7]


def main():
    verify()
    toc = "".join(f'<tr><td class="n">{n}차시</td><td>{t}</td><td class="l">오답노트 {linked_of(n)}</td></tr>'
                  for n, t in TYPES.items())
    cover = (
        '<section class="cover"><div class="t1">11월 10일 오답 다시 풀기 오답노트와 함께 보는</div>'
        '<div class="t2">소수의 곱셈 활용 차근차근</div>'
        '<div class="t3"><span>수학 5-2 · 4. 소수의 곱셈</span><span>이름<span class="f"></span></span></div>'
        '<div class="how"><b>이렇게 공부해요</b><br>'
        '① 차시마다 앞쪽은 <b>개념</b>, 뒤쪽은 <b>따라 해 봐요</b>예요. 그림을 먼저 보고 읽어요.<br>'
        '② <b>기억해요</b>를 가리고 말해 본 뒤, 맞았는지 확인해요.<br>'
        '③ <b>조심!</b>은 오답노트 문제에서 실수하기 쉬운 곳이에요.<br>'
        '④ 다 풀면 마지막 쪽에서 채점하고, 오답노트와 워크시트를 풀어 봐요.</div>'
        f'<table class="toc">{toc}</table></section>'
    )
    a = "".join(f'<div class="ag"><div class="h">{n}차시 {TYPES[n]}</div><div class="items">{"<br>".join(it)}</div></div>'
                for n, it in ANS)
    answers = f'<section class="answers"><h2>정답</h2><div class="cols">{a}</div></section>'
    html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            f'<title>소수의 곱셈 워크북 1208</title><style>{CSS}</style></head><body>{cover}{"".join(LESSONS)}{answers}</body></html>')
    with open("workbook.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
