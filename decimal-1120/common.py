"""2026.11.20 소수의 곱셈 학습지(10~20번) 오답 자료 공통 데이터.

사진 1장(IMG_2135): 빨간 동그라미 = 맞음, 빨간 사선 = 틀림.
틀린 문제: 17, 19, 20번. 나머지(10~16, 18번)는 동그라미.
"""

from fractions import Fraction as F

X = '<span class="op">×</span>'
EQ = '<span class="op">=</span>'
M = '<span class="op">−</span>'
P = '<span class="op">+</span>'
LT = '<span class="op">&lt;</span>'
BOX = '<span class="box"></span>'

FONT = "'Noto Sans CJK KR', 'Noto Sans KR', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif"

# 문제 유형(워크북 차시)
TYPES = {
    1: "□ 안에 들어갈 가장 큰 자연수",
    2: "시간을 소수로 바꿔 곱하기",
    3: "몇 배를 여러 번 곱하기",
}


def eqbox(t):
    return f"<div class='eqbox'>{t}</div>"


def bounce_svg(labels, scale=1.0, ask_last=True):
    """튀어 오르는 공. labels[0] = 떨어뜨린 높이, 이후 = 튀어 오른 높이(그림 높이는 0.6배씩 줄임)."""
    H0 = 100
    hs = [H0 * (0.6 ** i) for i in range(len(labels))]
    gx, gy = 30, 120
    W = 60 + 90 * len(labels)
    s = [f'<svg viewBox="0 0 {W} 150" width="{W * scale}" height="{150 * scale}">',
         f'<rect x="10" y="{gy}" width="{W - 20}" height="10" fill="#bbb"/>']
    x = gx + 20
    s.append(f'<line x1="{x}" y1="{gy}" x2="{x}" y2="{gy - hs[0]}" stroke="#000" stroke-width="1.3"/>')
    s.append(f'<circle cx="{x}" cy="{gy - hs[0] - 6}" r="6" fill="#999"/>')
    s.append(f'<text x="{x - 6}" y="{gy - hs[0] / 2}" font-size="12" text-anchor="end">{labels[0]}</text>')
    prev = x
    for i in range(1, len(labels)):
        h = hs[i]
        land = prev + 30 if i == 1 else prev
        top = land + 40
        nxt = top + 40
        if i == 1:
            s.append(f'<path d="M{x},{gy - hs[0]} Q{x + 22},{gy - hs[0]} {land},{gy}" fill="none" stroke="#000" stroke-width="1.2"/>')
        last = i == len(labels) - 1
        if last:
            s.append(f'<path d="M{land},{gy} Q{land + 4},{gy - h} {top},{gy - h}" fill="none" stroke="#000" stroke-width="1.2"/>')
            s.append(f'<circle cx="{top}" cy="{gy - h - 6}" r="6" fill="#999"/>')
        else:
            s.append(f'<path d="M{land},{gy} C{land + 4},{gy - h * 1.33} {nxt - 4},{gy - h * 1.33} {nxt},{gy}" fill="none" stroke="#000" stroke-width="1.2"/>')
        s.append(f'<line x1="{top}" y1="{gy}" x2="{top}" y2="{gy - h}" stroke="#c0392b" stroke-width="1" stroke-dasharray="3,2"/>')
        lab = labels[i]
        col = "#c0392b"
        s.append(f'<text x="{top + 5}" y="{gy - h / 2 + 4}" font-size="12" fill="{col}">{lab}</text>')
        s.append(f'<text x="{top}" y="{gy + 24}" font-size="10.5" text-anchor="middle" fill="#555">{"첫" if i == 1 else ["", "", "두", "세", "네"][i]} 번째</text>')
        prev = nxt
    s.append("</svg>")
    return "".join(s)


# n: 원래 번호, unit: 답 칸 단위, got: 서인이가 쓴 답, ans: 정답, steps: 풀이, careful: 조심할 점
PROBS = [
    dict(n=17, t=1, unit="", got="2○ (둘째 숫자가 빨간 8로 고쳐져 처음 숫자는 안 보여요)", ans="28",
         q=f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구해 보세요.{eqbox(f'{BOX} {LT} 3.9 {X} 7.21')}",
         steps=[f"3.9 {X} 7.21 → 39 {X} 721 = 28119, 소수점 아래 1 + 2 = 3자리 → 28.119",
                f"{BOX} {LT} 28.119 이므로 {BOX}에는 28.119보다 <b>작은</b> 자연수가 들어가요: …, 26, 27, 28",
                "그중 가장 큰 수 → <b>28</b>"],
         careful="곱 28.119는 서인이가 맞게 구했어요(풀이 흔적에 28.119가 있어요). 틀린 곳은 마지막 단계예요. "
                 "28.119를 <b>반올림하거나 올림해서 29로 쓰면 안 돼요</b>. 29는 28.119보다 커서 □ 안에 못 들어가요. "
                 "수직선에 28.119를 찍고 <b>바로 왼쪽</b> 자연수를 골라요."),
    dict(n=19, t=2, unit="km", got="330", ans="375 km",
         q="일정한 빠르기로 1시간에 150 km를 가는 열차가 있습니다. 이 열차가 2시간 30분 동안 이동한 거리는 몇 km인지 소수의 곱셈을 이용하여 구해 보세요.",
         steps=["1시간 = 60분이므로 30분 = 0.5시간, 2시간 30분 = <b>2.5시간</b>",
                f"이동한 거리 = 1시간에 가는 거리 {X} 시간 = 150 {X} 2.5",
                f"150 {X} 25 = 3750, 소수점 아래 1자리 → <b>375 km</b>",
                f"확인: 2시간 → 300 km, 30분(반 시간) → 75 km, 300 {P} 75 = 375 km"],
         careful="서인이 답 330은 150 × 2.2와 같아요. 2시간 30분을 2.3시간이나 2.2시간처럼 쓰면 안 돼요. "
                 "시간은 <b>60분이 1시간</b>이라서 30분은 30/60 = <b>0.5시간</b>이에요. "
                 "어림하면 2시간(300 km)과 3시간(450 km)의 딱 가운데쯤이어야 해요."),
    dict(n=20, t=3, unit="m", got="1.2", ans="0.72 m",
         q="떨어진 높이의 0.6배만큼 튀어 오르는 공이 있습니다. 높이가 2 m인 곳에서 이 공을 떨어뜨렸을 때 두 번째로 튀어 오른 공의 높이는 몇 m인가요?",
         fig=bounce_svg(["2 m", "", "?"], 1.0),
         steps=[f"첫 번째로 튀어 오른 높이: 2 {X} 0.6 = 1.2 (m)",
                f"두 번째로 튀어 오른 높이: 1.2 {X} 0.6 = <b>0.72 m</b>",
                f"한 식으로: 2 {X} 0.6 {X} 0.6 = 0.72"],
         careful="서인이는 200 × 0.6 = 120 (cm), 곧 <b>첫 번째</b> 높이 1.2 m에서 멈췄어요. "
                 "'두 번째'는 첫 번째 높이에서 다시 0.6배가 돼요. 그래서 0.6을 <b>두 번</b> 곱해요. "
                 "튈 때마다 낮아지니까 두 번째 높이는 1.2 m보다 작아야 해요."),
]

# 워크시트: 틀린 문제마다 비슷한 문제 4개 (원 번호, 문제, 단위, 정답, 풀이)
SIMILAR = [
    (17, f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구해 보세요.{eqbox(f'{BOX} {LT} 4.7 {X} 6.3')}", "", "29", "4.7 × 6.3 = 29.61"),
    (17, f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구해 보세요.{eqbox(f'{BOX} {LT} 2.8 {X} 5.25')}", "", "14", "2.8 × 5.25 = 14.7"),
    (17, f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구해 보세요.{eqbox(f'{BOX} {LT} 6.4 {X} 3.5')}", "", "22", "6.4 × 3.5 = 22.4"),
    (17, f"□ 안에 들어갈 수 있는 가장 큰 자연수를 구해 보세요.{eqbox(f'{BOX} {LT} 1.25 {X} 8')}", "", "9",
     "1.25 × 8 = 10, □ < 10이므로 10은 안 돼요"),
    (19, "1시간에 80 km를 가는 자동차가 있습니다. 이 자동차가 같은 빠르기로 3시간 30분 동안 간 거리는 몇 km인가요?",
     "km", "280 km", "3시간 30분 = 3.5시간, 80 × 3.5 = 280"),
    (19, "1시간에 60 km를 가는 버스가 있습니다. 이 버스가 같은 빠르기로 1시간 15분 동안 간 거리는 몇 km인가요?",
     "km", "75 km", "15분 = 0.25시간, 60 × 1.25 = 75"),
    (19, "1시간에 4.2 km를 걷는 사람이 같은 빠르기로 2시간 45분 동안 걸은 거리는 몇 km인가요?",
     "km", "11.55 km", "45분 = 0.75시간, 4.2 × 2.75 = 11.55"),
    (19, "1시간에 120 km를 가는 기차가 있습니다. 이 기차가 같은 빠르기로 1시간 12분 동안 간 거리는 몇 km인가요?",
     "km", "144 km", "12분 = 0.2시간, 120 × 1.2 = 144"),
    (20, "떨어진 높이의 0.5배만큼 튀어 오르는 공을 4 m 높이에서 떨어뜨렸습니다. 두 번째로 튀어 오른 높이는 몇 m인가요?",
     "m", "1 m", "4 × 0.5 = 2, 2 × 0.5 = 1"),
    (20, "떨어진 높이의 0.8배만큼 튀어 오르는 공을 5 m 높이에서 떨어뜨렸습니다. 두 번째로 튀어 오른 높이는 몇 m인가요?",
     "m", "3.2 m", "5 × 0.8 = 4, 4 × 0.8 = 3.2"),
    (20, "떨어진 높이의 0.7배만큼 튀어 오르는 공을 1.5 m 높이에서 떨어뜨렸습니다. 두 번째로 튀어 오른 높이는 몇 m인가요?",
     "m", "0.735 m", "1.5 × 0.7 = 1.05, 1.05 × 0.7 = 0.735"),
    (20, "떨어진 높이의 0.4배만큼 튀어 오르는 공을 3 m 높이에서 떨어뜨렸습니다. <b>세 번째</b>로 튀어 오른 높이는 몇 m인가요?",
     "m", "0.192 m", "3 × 0.4 = 1.2, 1.2 × 0.4 = 0.48, 0.48 × 0.4 = 0.192"),
]


def biggest_below(v):
    """v보다 작은 가장 큰 자연수."""
    k = int(v)
    return k - 1 if k == v else k


def check():
    f = F
    assert f("3.9") * f("7.21") == f("28.119") and biggest_below(f("28.119")) == 28
    assert 150 * f("2.5") == 375 and 150 * f("2.2") == 330
    assert 2 * f("0.6") == f("1.2") and 2 * f("0.6") ** 2 == f("0.72")
    # 비슷한 문제
    assert biggest_below(f("4.7") * f("6.3")) == 29 and f("4.7") * f("6.3") == f("29.61")
    assert biggest_below(f("2.8") * f("5.25")) == 14 and f("2.8") * f("5.25") == f("14.7")
    assert biggest_below(f("6.4") * f("3.5")) == 22 and f("6.4") * f("3.5") == f("22.4")
    assert biggest_below(f("1.25") * 8) == 9
    assert 80 * f("3.5") == 280 and 60 * f("1.25") == 75 and f("4.2") * f("2.75") == f("11.55")
    assert 120 * f("1.2") == 144 and f(12, 60) == f("0.2") and f(45, 60) == f("0.75") and f(15, 60) == f("0.25")
    assert 4 * f("0.5") ** 2 == 1 and 5 * f("0.8") ** 2 == f("3.2")
    assert f("1.5") * f("0.7") ** 2 == f("0.735") and 3 * f("0.4") ** 3 == f("0.192")
    assert [p["n"] for p in PROBS] == [17, 19, 20]


BASE_CSS = f"""
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: {FONT}; color: #000; word-break: keep-all; }}
.op {{ font-family: 'DejaVu Sans', sans-serif; font-size: 0.95em; margin: 0 0.15em; }}
.box {{ display: inline-block; width: 2.1em; height: 1.5em; border: 1.3px solid #000; vertical-align: middle; }}
.eqbox {{ border: 1px solid #555; padding: 2mm 4mm; margin: 2mm 0 1mm; text-align: center; font-size: 12pt; max-width: 85mm; }}
.eqcol {{ margin: 2mm 0 1mm 6mm; font-size: 12pt; line-height: 2.2; }}
.fig {{ margin: 1mm 0 0 4mm; }}
svg text {{ font-family: {FONT}; }}
"""

if __name__ == "__main__":
    check()
    print("ok")
