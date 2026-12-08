"""워크북: 11월 10일 오답 27문제의 개념을 8차시로 쉽게 익힌다(차시마다 개념 쪽 + 연습 쪽).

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
            "6번, 7번은 '두 사람'의 × 2와 m → km 바꾸기를 빠뜨리기 쉬워요."),
]), [
    f"한 달에 0.9 cm씩 자라는 식물은 1년 동안 몇 cm 자랄까요?{ans('cm')}",
    f"둘레가 150 m인 운동장을 3바퀴 반 달리면 몇 m를 달린 것일까요?{ans('m')}",
    f"한 상자에 3.05 kg씩 담긴 귤이 16상자 있습니다. 귤은 모두 몇 kg일까요?{ans('kg')}",
    f"두 사람이 매일 둘레 200 m인 운동장을 1바퀴 반씩 달립니다. 1주일 동안 두 사람이 달린 거리의 합은 몇 km일까요?{ans('km')}",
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
            "18번은 천왕성과 수성을 <b>둘 다</b> 계산해서 33 kg에 가까운 쪽을 골라요."),
]), [
    f"2 m의 0.3배는 몇 m일까요?{ans('m')}",
    f"0.7 L의 0.5만큼은 몇 L일까요?{ans('L')}",
    f"쌀 3.2 kg의 0.25만큼을 먹었습니다. 남은 쌀은 몇 kg일까요?{ans('kg')}",
    f"목성에서 잰 몸무게는 지구에서 잰 몸무게의 약 2.53배입니다. 지구에서 50 kg인 사람은 목성에서 약 몇 kg일까요?{ans('kg')}",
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
    careful("오답노트 4번은 16.2, 14, 16.5로 곱이 비슷해요. 소수 첫째 자리까지 보고 16.5가 가장 커요. 차는 16.5 − 14 = 2.5예요."),
]), [
    f"가장 큰 곱과 가장 작은 곱의 차를 구하세요.{eqbox(f'25 {X} 0.4&emsp;&emsp;16 {X} 0.5&emsp;&emsp;30 {X} 0.3')}{ans()}",
    f"가장 큰 곱과 가장 작은 곱의 차를 구하세요.{eqbox(f'48 {X} 0.5&emsp;&emsp;35 {X} 0.6&emsp;&emsp;26 {X} 0.8')}{ans()}",
    f"곱이 더 큰 쪽에 ○ 하세요.{eqbox(f'7 {X} 0.6&emsp;&emsp;(&emsp;&emsp;)&emsp;&emsp;&emsp;9 {X} 0.4&emsp;&emsp;(&emsp;&emsp;)')}",
    f"곱이 더 큰 쪽에 ○ 하세요.{eqbox(f'12 {X} 0.5&emsp;&emsp;(&emsp;&emsp;)&emsp;&emsp;&emsp;0.7 {X} 8&emsp;&emsp;(&emsp;&emsp;)')}",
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
    careful("오답노트 12번(48 × 70 = 3360 이용)은 70에 0이 있어서 3360에 3자리를 바로 찍으면 3.360으로 틀려요. "
            "48 × 7 = 336으로 생각하면 0.48 × 0.7 = <b>0.336</b>이에요. 어림(0.5 × 0.7 = 0.35쯤)으로 꼭 확인해요."),
]), [
    f"□ 안에 알맞은 수를 쓰세요.<div class='eqcol'>0.47 {X} 10 {EQ} {BOX}&emsp;&emsp;0.47 {X} 100 {EQ} {BOX}&emsp;&emsp;0.47 {X} 1000 {EQ} {BOX}</div>",
    f"25 {X} 13 {EQ} 325를 이용하여 □ 안에 알맞은 수를 쓰세요.<div class='eqcol'>2.5 {X} 1.3 {EQ} {BOX}&emsp;&emsp;&emsp;0.25 {X} 0.13 {EQ} {BOX}</div>",
    f"□ 안에 알맞은 수를 쓰세요.<div class='eqcol'>0.065 {X} {BOX} {EQ} 65&emsp;&emsp;&emsp;52.4 {X} {BOX} {EQ} 5240</div>",
    f"□ 안에 알맞은 수를 쓰세요.<div class='eqcol'>1.8 {X} 4.3 {EQ} 4.3 {X} {BOX}</div>",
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
    f"0.75 m는 몇 cm일까요?{ans('cm')}",
    f"128 cm는 몇 m일까요?{ans('m')}",
    f"0.592 m와 60.1 cm 중 더 긴 것을 쓰세요.{ans()}",
    f"1.5 kg은 몇 g일까요?{ans('g')}",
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
    careful("오답노트 21번은 칸 수 17을 그대로 쓰면 17 × 17 = 289가 돼요. 한 칸이 0.5 cm라서 길이는 <b>8.5 cm</b>예요. 20번은 둘레(7.2 × 4)와 헷갈리지 않아요."),
]), [
    f"한 변이 4.5 cm인 정사각형의 넓이를 구하세요.{ans('cm²')}",
    "직사각형의 넓이를 구하세요.<div class='fig'>" + rect_svg("6.5 cm", "3.2 cm", 130, 60, 0.9) + "</div>" + ans("cm²"),
    "메모지의 넓이를 구하세요.<div class='fig'>" + memo_svg(5.5, 4.5, 130, False) + "</div>" + ans("cm²"),
    f"한 변이 0.8 m인 정사각형 모양 타일의 넓이는 몇 m²일까요?{ans('m²')}",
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
            "곱이 딱 자연수(예: 30)로 나오면 그 수는 '30보다 큰'에 들어가지 않아요."),
]), [
    f"□ 안에 들어갈 수 있는 가장 작은 자연수를 구하세요.{eqbox(f'2.3 {X} 1.5 {LT} {BOX}')}{ans()}",
    f"1부터 9까지의 자연수 중 □ 안에 들어갈 수 있는 가장 작은 수를 구하세요.{eqbox(f'4.5 {X} 0.6 {LT} {BOX}')}{ans()}",
    f"□ 안에 들어갈 수 있는 자연수를 모두 구하세요.{eqbox(f'2.5 {X} 12 {LT} {BOX} {LT} 3.2 {X} 10')}{ans()}",
    f"□ 안에 들어갈 수 있는 자연수를 모두 구하세요.{eqbox(f'1.6 {X} 5 {LT} {BOX} {LT} 2.25 {X} 4.2')}{ans()}",
])

# ---------- 8차시 ----------
L8 = lesson(8, "자리에 넣고, 곱하고, 더하거나 빼요", "".join([
    concept("가♣나 = 가 × 나 − 5", (
        side("약속은 <b>계산 순서표</b>예요. 가 자리와 나 자리에 수를 넣기만 하면 돼요.")
        + stages(
            stage('<div class="bignum"><span class="ga">7</span>♣<span class="na">1.96</span></div>', "① 가 = 7, 나 = 1.96"),
            stage(f'<div class="bignum"><span class="ga">7</span> {X} <span class="na">1.96</span> {M} 5</div>', "② 약속대로 바꿔 쓰기"),
            stage(big(f"13.72 {M} 5"), "③ 곱셈 먼저"),
            stage(big("8.72"), "④ 마지막에 빼기"),
        )
        + side("소수와 자연수를 더하거나 뺄 때는 <b>일의 자리</b>끼리 맞춰요. 13.08 + 7은 7을 3 밑에 써서 20.08이에요.")
    )),
    rule("① 가, 나 자리에 수 넣기 ② <b>곱셈 먼저</b> ③ 더하기·빼기는 <b>일의 자리를 맞춰서</b>"),
    careful("오답노트 26번, 27번은 10월 27일 학습지에서도 틀렸던 문제예요. 지난번에는 곱셈(13.08, 13.72)까지는 맞고 "
            "마지막 더하기·빼기에서 자리를 잘못 맞췄어요. 이번엔 마지막 단계에서 한 번 더 확인해요."),
]), [
    f"가◇나 = 가 {X} 나 {P} 3이라고 약속할 때, 5◇1.4를 계산하세요.{ans()}",
    f"가◆나 = 가 {X} 나 {M} 2라고 약속할 때, 4◆2.35를 계산하세요.{ans()}",
    f"가●나 = 가 {X} 나 {P} 나라고 약속할 때, 3●1.5를 계산하세요.{ans()}",
    f"가▲나 = 가 {X} 나 {M} 가라고 약속할 때, 6▲2.5를 계산하세요.{ans()}",
])


ANS = [
    (1, ["1. 10.8 cm (0.9 × 12)", "2. 525 m (150 × 3.5)", "3. 48.8 kg (3.05 × 16)", "4. 4.2 km (200 × 1.5 × 2 × 7 = 4200 m)"]),
    (2, ["1. 0.6 m", "2. 0.35 L", "3. 2.4 kg (3.2 − 0.8)", "4. 약 126.5 kg (50 × 2.53)"]),
    (3, ["1. 2 (10, 8, 9 → 10 − 8)", "2. 3.2 (24, 21, 20.8 → 24 − 20.8)", "3. 7 × 0.6 (4.2 > 3.6)", "4. 12 × 0.5 (6 > 5.6)"]),
    (4, ["1. 4.7, 47, 470", "2. 3.25, 0.0325", "3. 1000, 100", "4. 1.8"]),
    (5, ["1. 75 cm", "2. 1.28 m", "3. 60.1 cm (0.592 m = 59.2 cm)", "4. 1500 g"]),
    (6, ["1. 20.25 cm²", "2. 20.8 cm² (6.5 × 3.2)", "3. 24.75 cm² (5.5 × 4.5)", "4. 0.64 m²"]),
    (7, ["1. 4 (곱 3.45)", "2. 3 (곱 2.7)", "3. 31 (30 < □ < 32)", "4. 9 (8 < □ < 9.45)"]),
    (8, ["1. 10 (7 + 3)", "2. 7.4 (9.4 − 2)", "3. 6 (4.5 + 1.5)", "4. 9 (15 − 6)"]),
]


def verify():
    check()
    f = F
    assert f("0.9") * 12 == f("10.8") and 150 * f("3.5") == 525 and f("3.05") * 16 == f("48.8")
    assert 200 * f("1.5") * 2 * 7 == 4200
    assert 2 * f("0.3") == f("0.6") and f("0.7") * f("0.5") == f("0.35")
    assert f("3.2") - f("3.2") * f("0.25") == f("2.4") and 50 * f("2.53") == f("126.5")
    a = [25 * f("0.4"), 16 * f("0.5"), 30 * f("0.3")]
    assert (a, max(a) - min(a)) == ([10, 8, 9], 2)
    a = [48 * f("0.5"), 35 * f("0.6"), 26 * f("0.8")]
    assert max(a) - min(a) == f("3.2") and min(a) == f("20.8")
    assert 7 * f("0.6") > 9 * f("0.4") and 12 * f("0.5") > f("0.7") * 8
    assert f("0.47") * 1000 == 470 and 25 * 13 == 325 and f("2.5") * f("1.3") == f("3.25")
    assert f("0.25") * f("0.13") == f("0.0325") and f("0.065") * 1000 == 65 and f("52.4") * 100 == 5240
    assert f("0.592") * 100 < f("60.1")
    assert f("4.5") ** 2 == f("20.25") and f("6.5") * f("3.2") == f("20.8") and f("5.5") * f("4.5") == f("24.75")
    assert f("0.8") ** 2 == f("0.64")
    assert f("2.3") * f("1.5") == f("3.45") and f("4.5") * f("0.6") == f("2.7")
    assert [k for k in range(99) if f("2.5") * 12 < k < f("3.2") * 10] == [31]
    assert [k for k in range(99) if f("1.6") * 5 < k < f("2.25") * f("4.2")] == [9]
    assert 5 * f("1.4") + 3 == 10 and 4 * f("2.35") - 2 == f("7.4") and 3 * f("1.5") + f("1.5") == 6
    assert 6 * f("2.5") - 6 == 9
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

LESSONS = [L1, L2, L3, L4, L5, L6, L7, L8]


def main():
    verify()
    toc = "".join(f'<tr><td class="n">{n}차시</td><td>{t}</td><td class="l">오답노트 {linked_of(n)}</td></tr>'
                  for n, t in TYPES.items())
    cover = (
        '<section class="cover"><div class="t1">2026년 11월 10일 학습지 오답노트와 함께 보는</div>'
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
            f'<title>소수의 곱셈 워크북 1110</title><style>{CSS}</style></head><body>{cover}{"".join(LESSONS)}{answers}</body></html>')
    with open("workbook.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
