// HTML -> PDF (배경색 인쇄 켬). 사용법: node render_pdf.js in.html out.pdf [nofooter]
// nofooter가 없으면 아래쪽 가운데에 쪽 번호를 넣는다.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [inp, out, flag] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const footer = flag !== 'nofooter';
  await page.pdf({
    path: out,
    format: 'A4',
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: footer,
    headerTemplate: '<span></span>',
    footerTemplate: footer
      ? '<div style="width:100%;text-align:center;font-size:8pt;color:#777;font-family:\'Noto Sans CJK KR\',sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'
      : '<span></span>',
  });
  await browser.close();
})();
