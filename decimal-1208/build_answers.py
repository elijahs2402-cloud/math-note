"""오답노트 + 워크시트 답안지(정답과 풀이).

python3 build_answers.py  ->  answers.html
node ../render_pdf.js answers.html answers.pdf
"""

from common import PROBS, SIMILAR, TYPES, BASE_CSS, check

CSS = BASE_CSS + """
@page { size: A4; margin: 13mm 14mm 15mm; }
body { font-size: 10.5pt; }
.top .t1 { font-size: 10.5pt; color: #1d6b4f; font-weight: bold; }
.top .t2 { font-size: 18pt; font-weight: bold; margin: 1mm 0 0; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 3mm; margin-bottom: 5mm; }
.quick { border: 1px solid #1d6b4f; padding: 3mm 5mm 2mm; margin-bottom: 7mm; break-inside: avoid; }
.quick .h { font-weight: bold; color: #1d6b4f; margin-bottom: 1.5mm; }
.qg { display: grid; grid-template-columns: 1fr 1fr 1fr; column-gap: 6mm; }
.qg div { border-bottom: 1px dotted #bbb; padding: 1.3mm 0; display: flex; gap: 3mm; font-size: 10pt; }
.qg b { color: #1d6b4f; width: 7mm; flex: none; }
.sol { margin-bottom: 6mm; break-inside: avoid; }
.sh { display: flex; align-items: center; gap: 3.5mm; margin-bottom: 1.5mm; }
.sh .n { font-size: 14pt; font-weight: bold; color: #1d6b4f; }
.sh .a { border: 1px solid #1d6b4f; background: #d6ebe0; padding: 0.5mm 3mm; font-weight: bold; }
.sh .g { font-size: 9.5pt; color: #c0392b; }
.sh .k { font-size: 8.5pt; color: #24548a; margin-left: auto; }
ol { margin: 0 0 1.5mm; padding-left: 12mm; line-height: 1.9; }
.careful { background: #fff7e0; padding: 1.8mm 4mm; margin-left: 7mm; line-height: 1.75; font-size: 10pt; }
.careful b:first-child { color: #9a6b00; }
.part { break-before: page; }
.ws { display: grid; grid-template-columns: 10mm 36mm 1fr; column-gap: 2mm; border-bottom: 1px dotted #bbb; padding: 1.6mm 0; font-size: 10.5pt; line-height: 1.65; break-inside: avoid; }
.ws .n { color: #1d6b4f; font-weight: bold; }
.ws .r { font-weight: bold; }
.ws .o { color: #777; font-size: 9pt; }
"""


def main():
    check()
    quick = "".join(f'<div><b>{p["n"]}</b>{p["ans"]}</div>' for p in PROBS)
    sols = []
    for p in PROBS:
        steps = "".join(f"<li>{s}</li>" for s in p["steps"] if s)
        sols.append(
            f'<div class="sol"><div class="sh"><span class="n">{p["n"]:02d}</span>'
            f'<span class="a">정답 {p["ans"]}</span><span class="g">서인이 답: {p["got"]}</span><span class="k">워크북 {p["t"]}차시 · {TYPES[p["t"]]}</span></div>'
            f'<ol>{steps}</ol><div class="careful"><b>조심!</b> {p["careful"]}</div></div>'
        )
    part1 = (
        '<div class="top"><div class="t1">11월 10일 학습지 오답 다시 풀기(✓ 14문제) · 수학 5-2 4. 소수의 곱셈</div>'
        '<div class="t2">답안지 · 오답노트 정답과 풀이</div></div>'
        '<p style="font-size:9.5pt;color:#555;margin:-2mm 0 4mm;line-height:1.6">빨간 ✓ 문제 중 여러 개는 학습지에 맞는 답이 적혀 있어요. '
        '채점한 뒤 고쳐 쓴 답으로 보여서, 처음에 어디서 막혔는지 생각하며 다시 풀어 봐요.</p>'
        f'<div class="quick"><div class="h">빠른 정답</div><div class="qg">{quick}</div></div>'
        + "".join(sols)
    )
    rows = "".join(
        f'<div class="ws"><span class="n">{i + 1:02d}</span><span class="r">{ans}</span>'
        f'<span>{how}<br><span class="o">오답노트 {n}번과 비슷한 문제</span></span></div>'
        for i, (n, _q, _u, ans, how) in enumerate(SIMILAR)
    )
    part2 = (
        '<section class="part"><div class="top"><div class="t1">수학 5-2 4. 소수의 곱셈 (11월 10일 오답 다시 풀기)</div>'
        '<div class="t2">답안지 · 워크시트(비슷한 문제) 정답</div></div>'
        f"{rows}</section>"
    )
    html = (
        '<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        f'<title>답안지 소수의 곱셈 1208</title><style>{CSS}</style></head><body>{part1}{part2}</body></html>'
    )
    with open("answers.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
