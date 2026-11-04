"""오답노트 + 워크시트 답안지(정답과 풀이).

python3 build_answers.py  ->  answers.html
node ../render_pdf.js answers.html answers.pdf
"""

from common import WRONG, SIMILAR, BASE_CSS, check

CSS = BASE_CSS + """
@page { size: A4; margin: 13mm 14mm 15mm; }
body { font-size: 11pt; }
.top .t1 { font-size: 10.5pt; color: #1d6b4f; font-weight: bold; }
.top .t2 { font-size: 18pt; font-weight: bold; margin: 1mm 0 0; border-bottom: 2.5px solid #1d6b4f; padding-bottom: 3mm; margin-bottom: 5mm; }
.quick { border: 1px solid #1d6b4f; padding: 3mm 5mm 2mm; margin-bottom: 8mm; break-inside: avoid; }
.quick .h { font-weight: bold; color: #1d6b4f; margin-bottom: 1.5mm; }
.qg { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; }
.qg div { border-bottom: 1px dotted #bbb; padding: 1.6mm 0; display: flex; gap: 4mm; }
.qg b { color: #1d6b4f; width: 10mm; }
.sol { margin-bottom: 7mm; break-inside: avoid; }
.sh { display: flex; align-items: center; gap: 4mm; margin-bottom: 2mm; }
.sh .n { font-size: 15pt; font-weight: bold; color: #1d6b4f; }
.sh .a { border: 1px solid #1d6b4f; background: #d6ebe0; padding: 0.5mm 3mm; font-weight: bold; }
.sh .w { font-size: 9.5pt; color: #c0392b; }
.sh .w.blank { color: #9a6b00; }
ol { margin: 0 0 2mm; padding-left: 13mm; line-height: 1.95; }
.careful { background: #fff7e0; padding: 2mm 4mm; margin-left: 8mm; line-height: 1.8; font-size: 10.5pt; }
.careful b:first-child { color: #9a6b00; }
.part { break-before: page; }
.ws { display: grid; grid-template-columns: 12mm 30mm 1fr; column-gap: 2mm; border-bottom: 1px dotted #bbb; padding: 1.8mm 0; font-size: 10.5pt; line-height: 1.7; break-inside: avoid; }
.ws .n { color: #1d6b4f; font-weight: bold; }
.ws .r { font-weight: bold; }
.ws .o { color: #777; font-size: 9pt; }
"""


def main():
    check()
    quick = "".join(f'<div><b>{p["n"]}</b>{p["ans"]}</div>' for p in WRONG)
    sols = []
    for p in WRONG:
        if p["mark"] == "틀림":
            w = f'<span class="w">서인이가 쓴 답: {p["wrote"]}</span>'
        else:
            w = '<span class="w blank">비워 둔 문제</span>'
        steps = "".join(f"<li>{s}</li>" for s in p["steps"])
        sols.append(
            f'<div class="sol"><div class="sh"><span class="n">{p["n"]}</span>'
            f'<span class="a">정답 {p["ans"]}</span>{w}</div><ol>{steps}</ol>'
            f'<div class="careful"><b>조심!</b> {p["careful"]}</div></div>'
        )
    part1 = (
        '<div class="top"><div class="t1">2026년 10월 27일 학습지 · 수학 5-2 4. 소수의 곱셈</div>'
        '<div class="t2">답안지 · 오답노트 정답과 풀이</div></div>'
        f'<div class="quick"><div class="h">빠른 정답</div><div class="qg">{quick}</div></div>'
        + "".join(sols)
    )
    rows = "".join(
        f'<div class="ws"><span class="n">{i + 1}</span><span class="r">{ans}</span>'
        f'<span>{how}<br><span class="o">오답노트 {n}번과 비슷한 문제</span></span></div>'
        for i, (n, _q, _u, ans, how, _c) in enumerate(SIMILAR)
    )
    part2 = (
        '<section class="part"><div class="top"><div class="t1">수학 5-2 4. 소수의 곱셈</div>'
        '<div class="t2">답안지 · 워크시트(비슷한 문제) 정답과 풀이</div></div>'
        f"{rows}</section>"
    )
    html = (
        '<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        f'<title>답안지 소수의 곱셈</title><style>{CSS}</style></head><body>{part1}{part2}</body></html>'
    )
    with open("answers.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
