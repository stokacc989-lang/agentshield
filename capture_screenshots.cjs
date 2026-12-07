const { chromium } = require('/home/hatch/workspace/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 950 } });
  await page.goto('file:///home/hatch/workspace/slay-hacks/agentshield/index.html');
  await page.waitForTimeout(600);
  // 1: shopping audit (auto-loaded), dark
  await page.screenshot({ path: '/home/hatch/workspace/slay-hacks/agentshield/screenshots/01-shopping-audit.png' });
  // 2: coding preset + hardened prompt generated, scrolled to hardened section
  await page.click('[data-preset="coding"]');
  await page.waitForTimeout(400);
  await page.click('#hardenBtn');
  await page.waitForTimeout(300);
  await page.evaluate(() => document.querySelector('section[aria-label="Hardened prompt"]').scrollIntoView());
  await page.waitForTimeout(300);
  await page.screenshot({ path: '/home/hatch/workspace/slay-hacks/agentshield/screenshots/02-coding-hardened.png' });
  // 3: light theme, well-guarded preset (score 97)
  await page.evaluate(() => window.scrollTo(0,0));
  await page.click('#themeBtn');
  await page.click('[data-preset="hardened"]');
  await page.waitForTimeout(400);
  await page.screenshot({ path: '/home/hatch/workspace/slay-hacks/agentshield/screenshots/03-well-guarded-light.png' });
  // sanity: read score text
  const txt = await page.evaluate(() => document.querySelector('.gauge .num b')?.textContent);
  console.log('final gauge score:', txt);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
