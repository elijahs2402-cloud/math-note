"""워크시트: 오답노트 10문제마다 비슷한 문제 2개씩(20문제).

python3 build_worksheet.py  ->  worksheet.html
node ../render_pdf.js worksheet.html worksheet.pdf nofooter
"""

from common import SIMILAR, BASE_CSS, check

CSS = BASE_CSS + """
@page { size: A4; margin: 0; }
.page { width: 210mm; height: 297mm; overflow: hidden; padding: 12mm 14mm 10mm; page-break-after: always; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; }
header { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1.5px solid #000; padding-bottom: 3mm; margin-bottom: 2mm; }
header .t1 { font-size: 10pt; color: #1d6b4f; font-weight: bold; }
header .t2 { font-size: 17pt; font-weight: bold; margin-top: 1mm; }
header .info { font-size: 10.5pt; line-height: 2; }
header .info span { display: inline-block; border-bottom: 1px solid #000; width: 28mm; margin-left: 2mm; }
.small-head { font-size: 10pt; color: #1d6b4f; font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 2mm; margin-bottom: 2mm; }
.list { flex: 1; display: grid; grid-template-rows: repeat(4, 1fr); }
.p { display: flex; flex-direction: column; border-bottom: 1px dashed #bbb; padding: 4mm 0 2.5mm; min-height: 0; }
.p:last-child { border-bottom: none; }
.ph { display: grid; grid-template-columns: 12mm 1fr; }
.pn { font-size: 15pt; font-weight: bold; color: #1d6b4f; line-height: 1.3; }
.pq { font-size: 11.5pt; line-height: 1.85; }
.pq .eqbox { margin-left: 0; }
.space { flex: 1; }
.paren { text-align: right; font-size: 12pt; }
.from { font-size: 8.5pt; color: #999; margin-left: 12mm; }
footer { text-align: center; font-size: 9pt; color: #777; }
"""


def main():
    check()
    per = 4
    chunks = [SIMILAR[i:i + per] for i in range(0, len(SIMILAR), per)]
    pages = []
    k = 0
    for i, items in enumerate(chunks):
        if i == 0:
            head = ('<header><div><div class="t1">5학년 2학기 · 4. 소수의 곱셈</div>'
                    '<div class="t2">비슷한 문제 다시 풀기</div></div>'
                    '<div class="info">이름<span></span><br>날짜<span></span></div></header>')
        else:
            head = '<div class="small-head">비슷한 문제 다시 풀기 · 4. 소수의 곱셈</div>'
        body = []
        for n, q, unit, *_ in items:
            k += 1
            body.append(
                f'<div class="p"><div class="ph"><span class="pn">{k:02d}</span><div class="pq">{q}</div></div>'
                f'<div class="from">오답노트 {n}번과 비슷해요</div><div class="space"></div>'
                f'<div class="paren">(&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;{unit})</div></div>'
            )
        pages.append(f'<section class="page">{head}<div class="list">{"".join(body)}</div>'
                     f'<footer>{i + 1} / {len(chunks)}</footer></section>')
    html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8">'
            f'<title>워크시트 소수의 곱셈</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
    with open("worksheet.html", "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
