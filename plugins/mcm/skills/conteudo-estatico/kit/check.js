// MCM slide kit check: renders each slide to PNG next to its HTML and runs the hard rules. Exit 1 if any rule fails.
const { chromium } = require('playwright');  // preinstalled in Claude's workspace; do not reinstall
const path = require('path');
const MIN = { kicker: 28, title: 64, body: 36, quote: 56, label: 28 };
(async () => {
  const files = process.argv.slice(2);
  const browser = await chromium.launch();
  let fails = 0;
  for (const f of files) {
    const reel = f.includes('reel-cover');
    const page = await browser.newPage({ viewport: { width: 1080, height: reel ? 1920 : 1350 } });
    await page.goto('file://' + f);
    await page.evaluate(() => document.fonts.ready);
    const issues = await page.evaluate((MIN) => {
      const out = [];
      const slide = document.querySelector('.slide').getBoundingClientRect();
      const footer = document.querySelector('.footer');
      const fTop = footer ? footer.getBoundingClientRect().top : slide.bottom;
      document.querySelectorAll('[data-role]').forEach(el => {
        const role = el.dataset.role, fs = parseFloat(getComputedStyle(el).fontSize);
        if (MIN[role] && fs < MIN[role]) out.push(`${role} ${fs}px < ${MIN[role]}px`);
        const r = el.getBoundingClientRect();
        if (r.right > slide.right - 64 || r.left < slide.left + 64) out.push(`${role} outside side margin`);
        if (r.bottom > fTop - 40) out.push(`${role} runs into the footer`);
        if (el.scrollWidth > el.clientWidth + 1) out.push(`${role} overflows`);
      });
      if (document.querySelector('.reel')) {
        document.querySelectorAll('[data-role]').forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.top < 240 || r.bottom > 1680) out.push(`${el.dataset.role} outside the 3:4 grid crop`);
        });
      }
      const content = document.querySelector('.content');
      if (content) {
        const words = content.innerText.trim().split(/\s+/).length;
        const max = parseInt(content.dataset.maxWords || '55');
        if (words > max) out.push(`${words} words (max ${max}): split the slide`);
        content.querySelectorAll('[data-statement]').forEach(el => {
          const w = el.innerText.trim().split(/\s+/).length;
          if (w > 30) out.push(`a ${w}-word block (max 30): break it into statements`);
        });
      }
      return out;
    }, MIN);
    const png = f.replace(/\.html$/, '.png');
    await page.screenshot({ path: png });
    console.log(path.basename(png), issues.length ? 'FAIL: ' + issues.join('; ') : 'ok');
    fails += issues.length;
    await page.close();
  }
  await browser.close();
  process.exit(fails ? 1 : 0);
})();
