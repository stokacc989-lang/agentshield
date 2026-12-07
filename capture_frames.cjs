const { chromium } = require('/home/hatch/workspace/node_modules/playwright-core');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 950 } });
  await page.goto('file:///home/hatch/workspace/slay-hacks/agentshield/index.html');
  await page.waitForTimeout(600);
  await page.evaluate(() => document.querySelectorAll('.finding')[0].scrollIntoView({block:'center'}));
  await page.waitForTimeout(300);
  await page.screenshot({ path: '/home/hatch/workspace/slay-hacks/agentshield/screenshots/04-findings-detail.png' });
  await page.click('#hardenBtn');
  await page.waitForTimeout(300);
  await page.click('#applyBtn');
  await page.waitForTimeout(700);
  await page.screenshot({ path: '/home/hatch/workspace/slay-hacks/agentshield/screenshots/05-after-hardening-97.png' });
  const txt = await page.evaluate(() => document.querySelector('.gauge .num b')?.textContent);
  console.log('after apply score:', txt);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
