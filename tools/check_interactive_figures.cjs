// Drives every interactive lesson figure of a served build the way a reader would, at 1440 and 390 px, and fails
// when the viewer breaks one of its promises. Needs Playwright with Chromium (not available in CI; run before a
// pull request that touches the viewer or pins new interactive figures).
// Usage: node tools/check_interactive_figures.cjs http://localhost:4000 _site
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [origin, site] = process.argv.slice(2);
  const pages = [];
  const walk = (dir) => { for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name === 'index.html' && fs.readFileSync(p, 'utf8').includes('data-interactive=')) pages.push('/' + path.relative(site, dir) + '/');
  } };
  for (const root of ['academy', 'zh/academy']) if (fs.existsSync(path.join(site, root))) walk(path.join(site, root));
  const faults = []; let figures = 0, steps = 0;
  const browser = await chromium.launch();
  const isFrame = (u) => /\.f\d\d\.[^/]*svg/.test(u);
  for (const url of pages.sort()) for (const width of [1440, 390]) {
    const where = `${url} at ${width}`;
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    const requested = [];
    page.on('request', (r) => { if (isFrame(r.url())) requested.push(r.url()); });
    await page.goto(origin + url, { waitUntil: 'load' });
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(300);
    if (requested.length) faults.push(`${where}: ${requested.length} frame(s) fetched before the reader touched a control`);
    const count = await page.locator('figure[data-interactive]').count();
    for (let i = 0; i < count; i++) {
      const fig = page.locator('figure[data-interactive]').nth(i);
      const data = JSON.parse(await fig.getAttribute('data-interactive'));
      figures++;
      await fig.scrollIntoViewIfNeeded();
      const img = fig.locator('picture img');
      await img.evaluate((n) => n.complete || new Promise((r) => { n.onload = r; n.onerror = r; }));
      const box0 = await img.boundingBox();
      const narrowShown = /\.narrow\.svg/.test(await img.evaluate((n) => n.currentSrc));
      if ((width < 600) !== narrowShown) faults.push(`${where} ${data.figure}: wrong edition shown before any step`);
      if (!(await fig.locator('.afig-control').count())) { faults.push(`${where} ${data.figure}: no control`); continue; }
      const order = [...data.steps.keys()].filter((k) => k !== data.default).concat([data.default]);
      const control = data.kind === 'range' ? fig.locator('input[type=range]') : null;
      if (control) await control.focus(); else await fig.locator('.afig-control-step').nth(data.default).focus();
      let at = data.default;
      for (const k of order) {
        if (control) {                                           // keyboard only
          while (at !== k) { await page.keyboard.press(k > at ? 'ArrowRight' : 'ArrowLeft'); at += k > at ? 1 : -1; }
        } else {
          await fig.locator('.afig-control-step').nth(k).focus();
          await page.keyboard.press('Enter');
        }
        const frame = data.steps[k].frame;
        try {
          await page.waitForFunction(([n, f]) => { const im = document.querySelectorAll('figure[data-interactive]')[n].querySelector('img'); const name = im.currentSrc.split('/').pop(); return im.complete && im.naturalWidth > 0 && name.indexOf(f + '.') === 0 && !/^f\d\d\./.test(name.slice(f.length + 1)); }, [i, frame], { timeout: 5000 });
        } catch (e) { faults.push(`${where} ${data.figure}: step ${k} did not show ${frame}`); continue; }
        steps++;
        const state = await fig.evaluate((f) => ({ alt: f.querySelector('img').alt, live: f.querySelector('.afig-control-live').textContent,
          readouts: [...f.querySelectorAll('.afig-readout dd')].map((d) => d.textContent),
          value: (f.querySelector('.afig-control-value') || {}).textContent, valuetext: (f.querySelector('input[type=range]') || { getAttribute() {} }).getAttribute('aria-valuetext'),
          pressed: [...f.querySelectorAll('.afig-control-step')].map((b) => b.getAttribute('aria-pressed')).indexOf('true'),
          current: f.querySelector('img').currentSrc, markup: f.querySelector('.afig-control').querySelectorAll('script, a, img').length }));
        const s = data.steps[k];
        if (state.alt !== s.alt) faults.push(`${where} ${data.figure} step ${k}: alternative text not that of the step`);
        if (JSON.stringify(state.readouts) !== JSON.stringify(s.readouts.map((r) => r[1]))) faults.push(`${where} ${data.figure} step ${k}: read-outs ${state.readouts}`);
        if (!state.live.includes(s.value) || s.readouts.some((r) => !state.live.includes(r[1]))) faults.push(`${where} ${data.figure} step ${k}: not announced`);
        if (control && (state.value !== s.value || state.valuetext !== s.value)) faults.push(`${where} ${data.figure} step ${k}: value text ${state.value}`);
        if (!control && state.pressed !== k) faults.push(`${where} ${data.figure} step ${k}: pressed button`);
        if ((width < 600) !== /\.narrow\.svg/.test(state.current)) faults.push(`${where} ${data.figure} step ${k}: wrong edition`);
        if (state.markup) faults.push(`${where} ${data.figure}: markup inside the control`);
        const box = await img.boundingBox();
        if (Math.abs(box.height - box0.height) > 0.5 || Math.abs(box.width - box0.width) > 0.5) faults.push(`${where} ${data.figure} step ${k}: the picture changed size (${box0.width}x${box0.height} to ${box.width}x${box.height})`);
      }
      const over = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (over > 0) faults.push(`${where}: ${over} px wider than the screen with the control present`);
      const small = await fig.evaluate((f) => [...f.querySelectorAll('.afig-control *')].filter((n) => n.children.length === 0 && n.textContent.trim() && !n.closest('.afig-control-live') && parseFloat(getComputedStyle(n).fontSize) < 11).length);
      if (small) faults.push(`${where} ${data.figure}: ${small} control text(s) under 11 px`);
    }
    await page.close();
    // without script: the plain figure, no control
    const plain = await browser.newPage({ viewport: { width, height: 900 }, javaScriptEnabled: false });
    await plain.goto(origin + url);
    if (await plain.locator('.afig-control').count()) faults.push(`${where}: a control without script`);
    const srcs = await plain.locator('figure[data-interactive] img').evaluateAll((ns) => ns.map((n) => n.getAttribute('src')));
    if (srcs.some((s) => /\.f\d\d\./.test(s))) faults.push(`${where}: a frame as the plain figure`);
    await plain.close();
  }
  await browser.close();
  console.log(`${pages.length} lesson pages with interactive figures, ${figures} figure views at 1440 and 390 px, ${steps} steps shown by keyboard, ${faults.length} faults`);
  for (const f of faults) console.log('  ' + f);
  process.exit(faults.length || !figures ? 1 : 0);
})();
