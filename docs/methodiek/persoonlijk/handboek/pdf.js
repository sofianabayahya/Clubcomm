// Maakt voorbeeld.pdf en schermafbeeldingen van voorbeeld.html (Playwright, Chromium)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, process.env.BRON || 'voorbeeld.html')); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, (process.env.BRON || 'voorbeeld.html').replace('.html', '.pdf')), format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (process.argv[2]) { const n = await p.locator('.pagina').count();
    for (let i = 0; i < n; i++) await p.locator('.pagina').nth(i).screenshot({ path: `${process.argv[2]}/p${i + 1}.png` }); }
  await b.close();
})();
