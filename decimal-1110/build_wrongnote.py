"""2026.11.10 학습지 오답 '5-2 4. 소수의 곱셈' 오답노트(A4, 한 쪽에 4문제).

python3 build_wrongnote.py  ->  wrongnote.html
node ../render_pdf.js wrongnote.html wrongnote.pdf nofooter
"""

from common import PROBS, TYPES, BASE_CSS, check

CSS = BASE_CSS + """
@page { size: A4; margin: 0; }
.page { width: 210mm; height: 297mm; padding: 12mm 13mm 9mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
header { border-bottom: 2.5px solid #1d6b4f; padding-bottom: 3mm; margin-bottom: 3mm; display: flex; justify-content: space-between; align-items: flex-end; }
header .t1 { font-size: 11pt; color: #1d6b4f; font-weight: bold; }
header .t2 { font-size: 18pt; font-weight: bold; margin-top: 1mm; }
header .info { font-size: 11pt; white-space: nowrap; }
header .info span { display: inline-block; border-bottom: 1px solid #000; width: 26mm; margin-left: 2mm; }
.small-head { font-size: 10pt; color: #1d6b4f; font-weight: bold; border-bottom: 1.5px solid #1d6b4f; padding-bottom: 2mm; margin-bottom: 3mm; }
.grid { flex: 1; display: grid; gap: 3mm; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; min-height: 0; }
.item { border: 1px solid #999; padding: 3mm 3.5mm; display: flex; flex-direction: column; min-height: 0; }
.qh { display: flex; align-items: center; gap: 2.5mm; margin-bottom: 1mm; }
.num { font-size: 15pt; font-weight: bold; color: #1d6b4f; line-height: 1; }
.tag { font-size: 8.5pt; color: #24548a; border: 1px solid #24548a; padding: 0 1.5mm; }
.rep { font-size: 8.5pt; color: #c0392b; border: 1px solid #c0392b; padding: 0 1.5mm; }
.q { font-size: 10.5pt; line-height: 1.75; }
.q .eqbox { font-size: 11pt; }
.q .infobox { font-size: 9.5pt; }
.paren { text-align: right; font-size: 11.5pt; margin-top: 1mm; }
.work { flex: 1; min-height: 12mm; margin-top: 2mm; border-top: 1px dashed #aaa; }
.work span, .why { font-size: 9pt; color: #777; }
.why { display: flex; gap: 2mm; align-items: flex-end; margin-top: 1mm; }
.why i { flex: 1; border-bottom: 1px solid #bbb; height: 6mm; }
.note { font-size: 9.5pt; color: #555; margin: 0 0 3mm; line-height: 1.6; }
footer { text-align: center; font-size: 9pt; color: #777; margin-top: 2mm; }
"""


def item(p):
    tag = f'<span class="tag">{p["t"]}. {TYPES[p["t"]]}</span>'
    if p["n"] in (26, 27):
        tag += '<span class="rep">또 나왔어요</span>'
    unit = p["unit"]
    paren = "" if unit is None else f'<div class="paren">{p.get("pre", "")}(&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;{unit})</div>'
    return (
        f'<div class="item"><div class="qh"><span class="num">{p["n"]:02d}</span>{tag}</div>'
        f'<div class="q">{p["q"]}</div>'
        + (f'<div class="fig">{p["fig"]}</div>' if p.get("fig") else "")
        + paren
        + '<div class="work"><span>다시 풀기</span></div>'
        '<div class="why">틀린 까닭 <i></i></div></div>'
    )


def build():
    check()
    per = 4
    chunks = [PROBS[i:i + per] for i in range(0, len(PROBS), per)]
    total = len(chunks)
    pages = []
    for i, items in enumerate(chunks):
        if i == 0:
            head = (
                '<header><div><div class="t1">2026년 11월 10일 학습지 오답 · 수학 5-2 4. 소수의 곱셈</div>'
                '<div class="t2">오답노트</div></div>'
                '<div class="info">이름<span></span>&ensp;다시 푼 날<span></span></div></header>'
                '<div class="note">학습지 오답 27문제를 모두 옮겼어요. 번호는 학습지 번호 그대로이고, 파란 이름표는 워크북 차시예요. '
                '26번, 27번은 10월 27일 학습지에서도 틀렸던 문제예요.</div>'
            )
        else:
            head = '<div class="small-head">오답노트 · 4. 소수의 곱셈 (11월 10일)</div>'
        body = "".join(item(p) for p in items)
        pages.append(f'<section class="page">{head}<div class="grid">{body}</div>'
                     f'<footer>{i + 1} / {total}</footer></section>')
    html = (
        '<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        f'<title>오답노트 소수의 곱셈 1110</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    )
    with open("wrongnote.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    build()
