// Rendered size of every visible text inside inline figure SVGs, at phone and desktop widths.
// Usage: node tools/figures/check_text_size.cjs http://localhost:4000 /hub/tools/electrical-design/ /style/figures/ ...
// Fails when a text renders below 10.5 px or above 14 px (sub- and superscripts may go down to 8 px).
const { chromium } = require('playwright');
(async () => {
  const [base, ...paths] = process.argv.slice(2);
  const browser = await chromium.launch();
  let bad = 0, seen = 0;
  for (const width of [390, 1440]) {
    const page = await (await browser.newContext({ viewport: { width, height: 900 } })).newPage();
    for (const path of paths) {
      await page.goto(base + path, { waitUntil: 'networkidle' });
      const rows = await page.evaluate(() => [...document.querySelectorAll('figure.afig svg')].filter(s => getComputedStyle(s).display !== 'none' && s.viewBox.baseVal.width).flatMap(svg => {
        const scale = svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
        return [...svg.querySelectorAll('text, tspan')].filter(t => t.childNodes.length && [...t.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(t => ({
          px: parseFloat(getComputedStyle(t).fontSize) * scale, small: t.classList.contains('afig-subscript'), text: t.textContent.trim().slice(0, 24), scale }));
      }));
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth + 1);
      if (overflow) { bad++; console.log(`${width} ${path}: the page scrolls sideways`); }
      for (const r of rows) { seen++; const lo = r.small ? 8 : 10.5; if (r.px < lo || r.px > 14) { bad++; console.log(`${width} ${path}: "${r.text}" renders at ${r.px.toFixed(1)} px (scale ${r.scale.toFixed(2)})`); } }
    }
  }
  await browser.close();
  console.log(`${seen} figure texts checked, ${bad} outside 10.5 to 14 px`);
  process.exit(bad ? 1 : 0);
})();
