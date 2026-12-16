// Maakt een PDF (1280 × 720) en schermafbeeldingen van een dia-bestand (Playwright, Chromium)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const bron = process.env.BRON || 'themales-derde-man.html';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + path.join(__dirname, bron)); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(__dirname, bron.replace('.html', '.pdf')), width: '1280px', height: '720px', printBackground: true });
  if (process.argv[2]) { const n = await p.locator('.dia').count();
    for (let i = 0; i < n; i++) await p.locator('.dia').nth(i).screenshot({ path: `${process.argv[2]}/d${i + 1}.png` }); }
  await b.close(); })();
