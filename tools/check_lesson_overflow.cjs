// Opens every Academy lesson page of a served build at 390 px and fails when one is wider than the screen.
// Usage: node tools/check_lesson_overflow.cjs http://localhost:4000 _site
// Needs Playwright with Chromium. Where the MathJax host is blocked, formulas stay as source text, which is
// the wider case; the result line says whether MathJax loaded.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [origin, site] = process.argv.slice(2);
  const pages = [];
  const walk = (dir) => { for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name === 'index.html' && /academy-lesson-article/.test(fs.readFileSync(p, 'utf8'))) pages.push('/' + path.relative(site, dir) + '/');
  } };
  for (const root of ['academy', 'zh/academy']) if (fs.existsSync(path.join(site, root))) walk(path.join(site, root));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 390, height: 800 } });
  const bad = []; let mathjax = false;
  for (const url of pages.sort()) {
    await page.goto(origin + url);
    const r = await page.evaluate(() => {
      const over = document.documentElement.scrollWidth - window.innerWidth;
      let first = '';
      if (over > 0) for (const el of document.querySelectorAll('main *, article *')) {
        if (el.getBoundingClientRect().right > window.innerWidth + 1 && !el.closest('.lesson-scroll, pre')) { first = el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''); break; }
      }
      return { over, first, mathjax: !!(window.MathJax && window.MathJax.startup) };
    });
    mathjax = mathjax || r.mathjax;
    if (r.over > 0) bad.push(`${url} is ${r.over} px wider than 390 (first element past the edge: ${r.first || 'not found'})`);
  }
  await browser.close();
  console.log(`${pages.length} lesson pages opened at 390 px, ${bad.length} wider than the screen; MathJax ${mathjax ? 'loaded' : 'did not load (formulas shown as source text)'}`);
  for (const b of bad) console.log('  ' + b);
  process.exit(bad.length ? 1 : 0);
})();
