// usage: node tools/html_to_pdf.js <abs in.html> <out.pdf> "<footer label>"
const { chromium } = require('playwright');
(async () => {
  const [,, inp, out, label] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + inp); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: `<div style="font-size:8px;width:100%;text-align:center;color:#888">${label} · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>` });
  await b.close();
})();
