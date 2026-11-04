"""2026.10.27 학습지 오답 '5-2 4. 소수의 곱셈' 오답노트(A4).

python3 build_wrongnote.py  ->  wrongnote.html
node ../render_pdf.js wrongnote.html wrongnote.pdf nofooter
"""

from common import WRONG, BASE_CSS, check

CSS = BASE_CSS + """
@page { size: A4; margin: 0; }
.page { width: 210mm; height: 297mm; padding: 13mm 15mm 10mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
header { border-bottom: 2.5px solid #1d6b4f; padding-bottom: 3mm; margin-bottom: 4mm; display: flex; justify-content: space-between; align-items: flex-end; }
header .t1 { font-size: 11pt; color: #1d6b4f; font-weight: bold; }
header .t2 { font-size: 18pt; font-weight: bold; margin-top: 1mm; }
header .info { font-size: 11pt; white-space: nowrap; }
header .info span { display: inline-block; border-bottom: 1px solid #000; width: 26mm; margin-left: 2mm; }
.small-head { font-size: 10pt; color: #1d6b4f; font-weight: bold; border-bottom: 1.5px solid #1d6b4f; padding-bottom: 2mm; margin-bottom: 4mm; }
.grid { flex: 1; display: grid; gap: 4mm; grid-template-rows: 1fr 1fr; }
.item { border: 1px solid #999; padding: 3mm 4mm; display: flex; flex-direction: column; min-height: 0; }
.qh { display: flex; align-items: center; gap: 3mm; margin-bottom: 1mm; }
.num { font-size: 15pt; font-weight: bold; color: #1d6b4f; line-height: 1; }
.mark { font-size: 9pt; color: #c0392b; border: 1px solid #c0392b; padding: 0 1.5mm; }
.mark.blank { color: #9a6b00; border-color: #9a6b00; }
.q { font-size: 11.5pt; line-height: 1.8; }
.fig { margin: 1mm 0 0 4mm; }
.paren { text-align: right; font-size: 12pt; margin-top: 1mm; }
.work { flex: 1; min-height: 14mm; margin-top: 2mm; border-top: 1px dashed #aaa; }
.work span, .why { font-size: 9pt; color: #777; }
.why { display: flex; gap: 2mm; align-items: flex-end; margin-top: 1mm; }
.why i { flex: 1; border-bottom: 1px solid #bbb; height: 6mm; }
.note { font-size: 9.5pt; color: #555; margin: -1mm 0 3mm; }
footer { text-align: center; font-size: 9pt; color: #777; margin-top: 2mm; }
"""


def item(p):
    tag = '<span class="mark">✗ 틀림</span>' if p["mark"] == "틀림" else '<span class="mark blank">빈칸</span>'
    unit = p["unit"]
    paren = f'<div class="paren">(&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;{unit})</div>'
    return (
        f'<div class="item"><div class="qh"><span class="num">{p["n"]}</span>{tag}</div>'
        f'<div class="q">{p["q"]}</div>'
        + (f'<div class="fig">{p["fig"]}</div>' if p.get("fig") else "")
        + paren
        + '<div class="work"><span>다시 풀기</span></div>'
        '<div class="why">틀린 까닭 <i></i></div></div>'
    )


def build():
    check()
    per = 2
    chunks = [WRONG[i:i + per] for i in range(0, len(WRONG), per)]
    total = len(chunks)
    pages = []
    for i, items in enumerate(chunks):
        if i == 0:
            head = (
                '<header><div><div class="t1">2026년 10월 27일 학습지 · 수학 5-2 4. 소수의 곱셈</div>'
                '<div class="t2">오답노트</div></div>'
                '<div class="info">이름<span></span>&ensp;다시 푼 날<span></span></div></header>'
                '<div class="note">22문제 중 틀린 6문제(✗ 틀림)와 비워 둔 4문제(빈칸)를 모았어요. 번호는 학습지 번호 그대로예요.</div>'
            )
        else:
            head = '<div class="small-head">오답노트 · 4. 소수의 곱셈</div>'
        body = "".join(item(p) for p in items)
        pages.append(f'<section class="page">{head}<div class="grid">{body}</div>'
                     f'<footer>{i + 1} / {total}</footer></section>')
    html = (
        '<!doctype html><html lang="ko"><head><meta charset="utf-8">'
        f'<title>오답노트 소수의 곱셈</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    )
    with open("wrongnote.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    build()
