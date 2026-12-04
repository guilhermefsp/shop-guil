const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/book.html', { waitUntil: 'load' });
  await p.pdf({ path: process.argv[2] || (__dirname + '/book.pdf'), format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font:7pt Inter,Arial,sans-serif;color:#999;width:100%;text-align:center"><span class="pageNumber"></span> · Improvising on Guitar</div>',
    margin: { top: '18mm', bottom: '20mm', left: '17mm', right: '17mm' } });
  await b.close();
})();
