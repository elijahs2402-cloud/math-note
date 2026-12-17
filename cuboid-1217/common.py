"""2026.12 수학 5-2 단원평가 심화 1회 '5. 직육면체' 오답 자료 공통 데이터.

사진 3장(IMG_2418~2420, 20문제, 65점): 빨간 동그라미 = 맞음, 빨간 빗금 = 틀림.
틀린 문제: 1, 7, 11, 13, 15, 16, 20번(7문제 × 5점 = 35점 → 65점과 맞음).
"""

from figs import (FACES, perpendicular, cuboid, giftbox, net13, net16, netB, netC, cube_cross)

FONT = "'Noto Sans CJK KR', 'Noto Sans KR', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif"
X = '<span class="op">×</span>'
EQ = '<span class="op">=</span>'
P = '<span class="op">+</span>'
M = '<span class="op">−</span>'

TYPES = {
    1: "겨냥도와 전개도의 실선·점선",
    2: "한 면과 수직인 면 찾기",
    3: "보이는 것과 보이지 않는 것 세기",
    4: "전개도를 접으면 만나는 점",
    5: "면·모서리·꼭짓점의 수",
    6: "전개도에서 길이 찾기",
    7: "상자를 묶은 끈의 길이",
}

# 겨냥도에서 보이는 것 / 보이지 않는 것
SEEN = {"면": (3, 3), "모서리": (9, 3), "꼭짓점": (7, 1)}
CUBOID = {"면": 6, "모서리": 12, "꼭짓점": 8, "평행한 면 쌍": 3, "한 꼭짓점에서 만나는 면": 3,
          "한 꼭짓점에서 만나는 모서리": 3, "한 면과 수직인 면": 4}


def face_name(f):
    return "면 " + FACES[f]


def perp_text(f):
    return ", ".join(face_name(g) for g in perpendicular(f))


def choice_box(text):
    return f"<div class='infobox'>{text}</div>"


def two(a, b):
    return f"( {a} , {b} )"


def string_len(w, d, h, knot):
    """열십자로 묶은 끈: 가로 방향 한 바퀴(가로 2 + 높이 2) + 세로 방향 한 바퀴(세로 2 + 높이 2) + 매듭."""
    return 2 * w + 2 * d + 4 * h + knot


# ---------- 그림 ----------
N13 = net13()
N13_SHOW = [(2, 0), (8, 0), (2, 2), (8, 2), (2, 7), (8, 7), (10, 7)]
N13_BOX = [(16, 2), (16, 7), (10, 13)]
FIG13 = (f'<div class="figrow">{N13.svg(show=N13_SHOW, boxes=N13_BOX, shade=range(6), scale=0.78)}'
         f'<span class="farr">➜</span>{cuboid(6, 5, 2, s=11, k=0.9, labels="ㄱㄴㄷㄹㅁㅂㅅ", shade=(), scale=0.78)}</div>')

N16 = net16()
N16_DIMS = [(5, 13, 24, 13, "㉠", 1), (24, 5, 24, 13, "㉡", -1)]
FIG16 = (f'<div class="figrow">{cuboid(5, 8, 7, s=9, shade=["bottom"], dims={"w": "5 cm", "d": "7 cm", "h": "8 cm"}, scale=0.9)}'
         f'<span class="farr">➜</span></div><div class="figrow">{N16.svg(shade=[5], dims=N16_DIMS, scale=1.0)}</div>')

FIG07 = cuboid(6, 5, 8, s=13, labels=True, shade=["back"], scale=0.95)
FIG11 = cuboid(4, 6, 4, s=13, scale=0.9)
FIG20 = giftbox(16, 16, 16, s=6.2, dims={"h": "16 cm"}, scale=0.95)


# n: 원래 번호, t: 워크북 차시, unit: 답 칸 단위(None이면 답 칸 없음), got: 서인이 답, ans: 정답
PROBS = [
    dict(n=1, t=1, unit=None, got="잘린 모서리 → 점선, 잘리지 않은 모서리 → 실선 (거꾸로 ○표)", ans="실선, 점선",
         q="알맞은 말에 ○표 하세요." + choice_box(
             f"직육면체의 전개도에서 잘린 모서리는 {two('실선', '점선')}, 잘리지 않은 모서리는 {two('실선', '점선')}으로 나타냅니다."),
         steps=["전개도는 상자를 모서리를 따라 <b>잘라서</b> 펼친 그림이에요.",
                "잘린 모서리는 전개도의 바깥 테두리가 돼요 → <b>실선</b>",
                "잘리지 않은 모서리는 다시 접는 선이에요 → <b>점선</b>"],
         careful="겨냥도의 '보이지 않는 모서리 = 점선'과 헷갈렸어요. 전개도에서 점선은 <b>접는 선</b>이에요. "
                 "가위로 자르는 곳은 실선, 접는 곳은 점선이라고 기억해요."),
    dict(n=7, t=2, unit=None, after='<div class="ansline">답 <i></i></div>', got="면 ㄷㅅㅇㄹ, 면 ㄴㅂㄷㄱ, 면 ㄷ(?)ㅂㅅㅇ, 면 ㄱㄴㄷㄹ", ans=perp_text("back"),
         q="직육면체에서 색칠한 면과 수직인 면을 모두 찾아 써 보세요.", fig=FIG07,
         steps=["색칠한 면은 뒤쪽 면 ㄱㅁㅇㄹ이에요.",
                "이 면과 <b>평행한</b> 면은 마주 보는 앞면 ㄴㅂㅅㄷ 하나뿐이에요.",
                "나머지 4개 면이 모두 수직이에요: " + perp_text("back")],
         careful="그림에서 <b>ㄷ과 ㅁ이 아주 가까이</b> 있어요. ㄷ은 앞쪽 위 꼭짓점, ㅁ은 ㄱ 바로 아래의 보이지 않는 꼭짓점이에요. "
                 "서인이가 쓴 'ㄴㅂㄷㄱ'은 면이 아니에요(ㅁ 자리에 ㄷ을 썼어요). 면 이름은 네 꼭짓점을 <b>한 바퀴 돌며</b> 읽고, "
                 "네 점이 정말 한 면 위에 있는지 손가락으로 짚어 확인해요."),
    dict(n=11, t=3, unit="개", got="11", ans="8개",
         q="오른쪽 직육면체의 겨냥도에서 보이는 모서리와 보이지 않는 꼭짓점의 수의 차는 몇 개인가요?", fig=FIG11,
         steps=["보이는 모서리(실선): <b>9개</b> (모서리 12개 중 점선 3개를 뺀 수)",
                "보이지 않는 꼭짓점: 점선 3개가 만나는 곳 <b>1개</b>",
                f"9 {M} 1 {EQ} <b>8개</b>"],
         careful="서인이는 모서리를 <b>12개</b>로 세고 12 − 1 = 11로 계산했어요. 12는 모든 모서리의 수예요. "
                 "문제가 '보이는' 모서리를 물었으니 실선만 세요(9개)."),
    dict(n=13, t=4, unit=None, got="맨 위 칸에 ㄹ", ans="위에서부터 ㄱ, ㅁ, ㅁ",
         q="전개도를 접어서 오른쪽 직육면체를 만들었습니다. □ 안에 알맞은 기호를 써넣으세요.", fig=FIG13,
         steps=["가운데 큰 면 ㄴㄷㅅㅂ이 앞면, 그 위 면이 윗면 ㄱㄴㄷㄹ이에요.",
                "앞면 오른쪽 좁은 면은 오른쪽 면 ㄷㄹㅇㅅ, 그 옆 큰 면은 뒷면이에요.",
                "뒷면은 오른쪽 면의 ㄹ, ㅇ에 붙어 있으니 맨 오른쪽 위 = <b>ㄱ</b>, 아래 = <b>ㅁ</b>이에요.",
                "아래로 내려온 면은 밑면이에요. ㅇ에서 이어진 아래쪽 끝 = <b>ㅁ</b>"],
         careful="ㄹ 옆이라서 맨 위 칸에 다시 ㄹ을 썼어요. 한 점에서 만나는 선분끼리는 <b>길이가 같아야</b> 해요. "
                 "뒷면의 윗변은 ㄹ에서 출발해 윗면의 ㄹ–ㄱ 모서리와 맞닿으니 끝점은 ㄱ이에요. "
                 "전개도에서는 같은 꼭짓점 이름이 <b>여러 번</b> 나올 수 있어요."),
    dict(n=15, t=5, unit=None, got="■ = 3, ▲ = 12, 3 + 12 = 15", ans="6",
         q="■+▲의 값을 구하려고 합니다. 풀이 과정을 쓰고 답을 구해 보세요." + choice_box(
             "· 정육면체에서 서로 평행한 면은 모두 ■쌍 있습니다.<br>· 직육면체에서 한 꼭짓점에서 만나는 면은 모두 ▲개입니다."),
         steps=["마주 보는 면이 평행해요: 위–아래, 앞–뒤, 왼쪽–오른쪽 → ■ = <b>3</b>",
                "한 꼭짓점을 손가락으로 짚으면 만나는 면은 3개 → ▲ = <b>3</b>",
                f"■ {P} ▲ {EQ} 3 {P} 3 {EQ} <b>6</b>"],
         careful="▲를 12(모서리의 수)로 썼어요. 문제의 낱말을 끝까지 읽어요. '한 꼭짓점에서 만나는 <b>면</b>'이에요. "
                 "꼭짓점 하나에서는 면도 3개, 모서리도 3개만 만나요."),
    dict(n=16, t=6, unit=None, got="㉠ 39 cm, ㉡ 8 cm", ans="㉠ 19 cm, ㉡ 8 cm", pre="",
         q="왼쪽 직육면체를 보고 전개도를 그린 것입니다. ㉠과 ㉡의 길이는 각각 몇 cm인가요?", fig=FIG16,
         after='<div class="paren">㉠ (&emsp;&emsp;&emsp;&emsp;cm)&emsp;㉡ (&emsp;&emsp;&emsp;&emsp;cm)</div>',
         steps=["색칠한 면(밑면)은 가로 5 cm, 세로 7 cm예요. 옆면 4개가 띠처럼 이어져 있어요.",
                "띠의 아래쪽 변 길이는 차례로 5, 7, 5, 7 cm. ㉠은 색칠한 면 <b>오른쪽부터</b>예요.",
                f"㉠ = 7 {P} 5 {P} 7 {EQ} <b>19 cm</b>&emsp;㉡ = 옆면의 높이 = <b>8 cm</b>"],
         careful="㉡ 8 cm는 맞았어요. ㉠은 점선 호가 <b>어디서 시작해서 어디서 끝나는지</b> 먼저 봐요. "
                 "호는 색칠한 면 바로 오른쪽에서 시작해요. 변마다 길이를 적은 뒤 호 안에 든 것만 더해요."),
    dict(n=20, t=7, unit="cm", got="(빈칸) 16 × 4 = 64까지 계산", ans="146 cm",
         q="정육면체 모양의 상자를 끈으로 묶었습니다. 매듭에 사용된 끈의 길이가 18 cm라면 사용한 끈의 길이는 모두 몇 cm인가요?",
         fig=FIG20,
         steps=["끈은 가로 방향으로 한 바퀴, 세로 방향으로 한 바퀴 둘렀어요.",
                f"한 바퀴는 16 cm짜리 4개 → 16 {X} 4 {EQ} 64 (cm)",
                f"두 바퀴: 64 {X} 2 {EQ} 128 (cm), 곧 16 cm가 <b>8번</b>",
                f"매듭까지: 128 {P} 18 {EQ} <b>146 cm</b>"],
         careful="64는 <b>한 바퀴</b>예요. 그림에서 끈이 윗면에서 열십자(+)로 만나니까 두 바퀴예요. "
                 "보이지 않는 뒤쪽, 아래쪽에도 끈이 지나가요. 16 cm가 몇 번 나오는지 손가락으로 따라가며 세요."),
]


# ---------- 워크시트: 틀린 문제마다 비슷한 문제 2개 ----------
NB = netB()
NB_LAB = NB.point_labels()
NB_SHOW = [(2, 0), (7, 0), (0, 2), (2, 2), (7, 2), (9, 2), (2, 5), (7, 5), (9, 5)]
NB_BOX = [(14, 2), (14, 5)]
N16b = net16(4, 3, 5, s=10)
N16b_LAB = N16b.point_labels()
N16b_SHOW = [(0, 4), (4, 4), (7, 4), (11, 4), (0, 9), (4, 9), (7, 9), (11, 9)]
N16b_BOX = [(0, 12), (4, 12)]
N16c = net16(4, 6, 5, s=7)
NC = netC(5, 4, 3, s=9)

SIMILAR = [
    (1, "알맞은 말에 ○표 하세요." + choice_box(
        f"직육면체의 겨냥도에서 보이는 모서리는 {two('실선', '점선')}으로, 보이지 않는 모서리는 {two('실선', '점선')}으로 그립니다."),
     None, "실선, 점선", "겨냥도: 보이면 실선, 안 보이면 점선"),
    (1, "직육면체의 전개도에서 접는 선(잘리지 않은 모서리)은 ( 실선 , 점선 )으로 그립니다. "
        "아래 전개도에서 점선은 모두 몇 개인가요?" + f'<div class="fig">{NB.svg(scale=0.9)}</div>',
     "개", "점선, 5개", "면 6개를 이어 붙이는 곳이 5군데예요"),
    (7, "직육면체에서 색칠한 면과 수직인 면을 모두 찾아 써 보세요."
        + f'<div class="fig">{cuboid(6, 4, 6, s=12, labels=True, shade=["front"], scale=1.3)}</div>',
     "", perp_text("front"), "평행한 면 ㄱㅁㅇㄹ만 빼고 4개"),
    (7, "직육면체에서 색칠한 면과 수직인 면을 모두 찾아 써 보세요."
        + f'<div class="fig">{cuboid(6, 4, 6, s=12, labels=True, shade=["bottom"], scale=1.3)}</div>',
     "", perp_text("bottom"), "평행한 면 ㄱㄴㄷㄹ만 빼고 4개"),
    (11, "직육면체의 겨냥도에서 보이는 모서리의 수와 보이지 않는 면의 수의 합은 몇 개인가요?"
         + f'<div class="fig">{cuboid(6, 3, 5, s=12, scale=1.3)}</div>',
     "개", "12개", "보이는 모서리 9 + 보이지 않는 면 3 = 12"),
    (11, "직육면체의 겨냥도에서 보이는 꼭짓점의 수와 보이지 않는 모서리의 수의 차는 몇 개인가요?"
         + f'<div class="fig">{cuboid(4, 5, 5, s=12, scale=1.3)}</div>',
     "개", "4개", "보이는 꼭짓점 7 − 보이지 않는 모서리 3 = 4"),
    (13, "전개도를 접어서 직육면체를 만들었습니다. □ 안에 알맞은 기호를 써넣으세요."
         + f'<div class="fig">{NB.svg(show=NB_SHOW, boxes=NB_BOX, scale=0.95)}</div>',
     None, f"위 {NB_LAB[(14, 2)]}, 아래 {NB_LAB[(14, 5)]}", "맨 오른쪽 면은 뒷면 ㄹㄱㅁㅇ"),
    (13, "전개도를 접어서 직육면체를 만들었습니다. □ 안에 알맞은 기호를 써넣으세요."
         + f'<div class="fig">{N16b.svg(show=N16b_SHOW, boxes=N16b_BOX, scale=0.95)}</div>',
     None, f"왼쪽 {N16b_LAB[(0, 12)]}, 오른쪽 {N16b_LAB[(4, 12)]}", "아래로 내려온 면은 밑면 ㅂㅅㅇㅁ"),
    (15, "■+▲의 값을 구해 보세요." + choice_box(
        "· 직육면체에서 한 면과 수직인 면은 모두 ■개입니다.<br>· 직육면체의 모서리는 모두 ▲개입니다."),
     "", "16", "■ = 4, ▲ = 12"),
    (15, "■×▲의 값을 구해 보세요." + choice_box(
        "· 정육면체에서 서로 평행한 면은 모두 ■쌍 있습니다.<br>· 정육면체에서 한 꼭짓점에서 만나는 모서리는 모두 ▲개입니다."),
     "", "9", "■ = 3, ▲ = 3"),
    (16, "직육면체(가로 4 cm, 세로 6 cm, 높이 5 cm)의 전개도입니다. ㉠과 ㉡의 길이는 각각 몇 cm인가요?"
         + f'<div class="fig">{N16c.svg(shade=[5], dims=[(4, 9, 20, 9, "㉠", 1), (20, 4, 20, 9, "㉡", -1)], scale=0.95)}</div>',
     "㉠㉡", "㉠ 16 cm, ㉡ 5 cm", "㉠ = 6 + 4 + 6, ㉡ = 높이"),
    (16, "직육면체(가로 5 cm, 세로 3 cm, 높이 4 cm)의 전개도입니다. ㉠과 ㉡의 길이는 각각 몇 cm인가요?"
         + f'<div class="fig">{NC.svg(dims=[(5, 0, 5, 5, "㉠", 1), (0, 9, 8, 9, "㉡", 1)], scale=0.95)}</div>',
     "㉠㉡", "㉠ 5 cm, ㉡ 8 cm", "㉠ = 가로, ㉡ = 5 + 3"),
    (20, "한 모서리가 12 cm인 정육면체 모양의 상자를 그림처럼 끈으로 묶었습니다. 매듭에 20 cm를 썼다면 사용한 끈은 모두 몇 cm인가요?"
         + f'<div class="fig">{giftbox(12, 12, 12, s=6, dims={"h": "12 cm"}, scale=1.25)}</div>',
     "cm", "116 cm", "12 × 8 + 20 = 116"),
    (20, "직육면체 모양의 상자를 그림처럼 끈으로 묶었습니다. 매듭에 25 cm를 썼다면 사용한 끈은 모두 몇 cm인가요?"
         + f'<div class="fig">{giftbox(20, 10, 15, s=4.6, dims={"w": "20 cm", "h": "10 cm", "d": "15 cm"}, scale=1.25)}</div>',
     "cm", "135 cm", "20 × 2 + 15 × 2 + 10 × 4 + 25 = 135"),
]


def check():
    N13.check(6, 5, 2)
    lab = N13.point_labels()
    assert [lab[p] for p in N13_BOX] == ["ㄱ", "ㅁ", "ㅁ"]
    N16.check(5, 8, 7)
    assert 7 + 5 + 7 == 19
    assert set(perpendicular("back")) == {"top", "left", "right", "bottom"}
    assert SEEN["모서리"][0] - SEEN["꼭짓점"][1] == 8
    assert CUBOID["평행한 면 쌍"] + CUBOID["한 꼭짓점에서 만나는 면"] == 6
    assert string_len(16, 16, 16, 18) == 146 == 16 * 8 + 18
    # 워크시트
    NB.check(5, 3, 2)
    assert NB.folds() == 5 and NB_LAB[(14, 2)] == "ㄱ" and NB_LAB[(14, 5)] == "ㅁ"
    N16b.check(4, 5, 3)
    assert N16b_LAB[(0, 12)] == "ㅁ" and N16b_LAB[(4, 12)] == "ㅇ"
    N16c.check(4, 5, 6)
    NC.check(5, 4, 3)
    assert SEEN["모서리"][0] + SEEN["면"][1] == 12 and SEEN["꼭짓점"][0] - SEEN["모서리"][1] == 4
    assert CUBOID["한 면과 수직인 면"] + CUBOID["모서리"] == 16 and 3 * 3 == 9
    assert string_len(12, 12, 12, 20) == 116 and string_len(20, 15, 10, 25) == 135
    assert [p["n"] for p in PROBS] == [1, 7, 11, 13, 15, 16, 20] and len(SIMILAR) == 14


BASE_CSS = f"""
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: {FONT}; color: #000; word-break: keep-all; }}
.op {{ font-family: 'DejaVu Sans', sans-serif; font-size: 0.95em; margin: 0 0.15em; }}
.infobox {{ border: 1px solid #777; border-radius: 0; padding: 2mm 4mm; margin: 2mm 0 1mm; line-height: 1.9; max-width: 120mm; }}
.fig {{ margin: 1mm 0 0 4mm; }}
.figrow {{ display: flex; align-items: center; gap: 2mm; margin: 1mm 0 0 2mm; flex-wrap: nowrap; }}
.figrow svg {{ flex: 0 1 auto; min-width: 0; max-width: 100%; height: auto; }}
.farr {{ font-size: 14pt; color: #555; }}
svg text {{ font-family: {FONT}; }}
"""

if __name__ == "__main__":
    check()
    print("ok")
