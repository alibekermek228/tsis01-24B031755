import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const modules = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1205-35-0_26.1205.35.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/(\w:)/, '$1')), '..');
const evidence = path.join(root, 'docs', 'evidence');
await fs.mkdir(evidence, { recursive: true });
const { chromium } = await import(pathToFileURL(path.join(modules, 'playwright/index.mjs')).href);
const prefix = process.env.CHECK_BROWSER_PREFIX || 'local';
const baseUrl = process.env.CHECK_BASE_URL || 'http://127.0.0.1:4175/';
const executablePath = process.env.CHECK_BROWSER_EXE || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const browser = await chromium.launch({ headless: true, executablePath });
try {
  const page = await browser.newPage({ viewport: { width: 375, height: 812 }, deviceScaleFactor: 1 });
  await page.goto(baseUrl, { waitUntil: 'networkidle' });
  const localLoadMs = await page.evaluate(() => performance.getEntriesByType('navigation')[0]?.domContentLoadedEventEnd);
  if (!Number.isFinite(localLoadMs) || localLoadMs >= 3000) throw new Error(`local DOM content load exceeded 3 s: ${localLoadMs}`);
  console.log(`local DOM content load: ${Math.round(localLoadMs)} ms`);
  for (const [testId, language] of [['lang-kk', 'kk'], ['lang-ru', 'ru'], ['lang-en', 'en']]) {
    await page.getByTestId(testId).click();
    const state = await page.evaluate(() => ({ viewport: innerWidth, scroll: document.documentElement.scrollWidth, lang: document.documentElement.lang }));
    if (state.viewport !== 375 || state.scroll > 375 || state.lang !== language) {
      throw new Error(`${testId}: ${JSON.stringify(state)}`);
    }
    console.log(`${language}: ${JSON.stringify(state)}`);
  }
  await page.screenshot({ path: path.join(evidence, `${prefix}-mobile-375.png`), fullPage: true });
  await page.getByTestId('menu').click();
  const menuOpen = await page.getByTestId('menu').getAttribute('aria-expanded');
  if (menuOpen !== 'true') throw new Error(`menu did not open: ${menuOpen}`);
  await page.locator('[href="#privacy"]').last().click();
  const focus = await page.evaluate(() => ({ hash: location.hash, active: document.activeElement?.getAttribute('data-section'), scroll: document.documentElement.scrollWidth }));
  if (focus.hash !== '#privacy' || focus.active !== 'privacy' || focus.scroll > 375) throw new Error(`privacy navigation failed: ${JSON.stringify(focus)}`);
  console.log(`menu: ${JSON.stringify(focus)}`);
  await page.goto(baseUrl, { waitUntil: 'networkidle' });
  let reachedMenu = false;
  for (let i = 0; i < 25; i++) {
    await page.keyboard.press('Tab');
    const active = await page.evaluate(() => ({ testId: document.activeElement?.getAttribute('data-testid'), visible: document.activeElement?.matches(':focus-visible') }));
    if (active.testId === 'menu') {
      if (!active.visible) throw new Error('menu has no visible keyboard focus');
      reachedMenu = true;
      break;
    }
  }
  if (!reachedMenu) throw new Error('keyboard could not reach mobile menu');
  await page.keyboard.press('Enter');
  let reachedPrivacy = false;
  for (let i = 0; i < 25; i++) {
    await page.keyboard.press('Tab');
    const active = await page.evaluate(() => ({ href: document.activeElement?.getAttribute('href'), visible: document.activeElement?.matches(':focus-visible') }));
    if (active.href === '#privacy') {
      if (!active.visible) throw new Error('privacy link has no visible keyboard focus');
      reachedPrivacy = true;
      break;
    }
  }
  if (!reachedPrivacy) throw new Error('keyboard could not reach privacy link');
  await page.keyboard.press('Enter');
  const keyboard = await page.evaluate(() => ({ hash: location.hash, active: document.activeElement?.getAttribute('data-section') }));
  if (keyboard.hash !== '#privacy' || keyboard.active !== 'privacy') throw new Error(`keyboard navigation failed: ${JSON.stringify(keyboard)}`);
  console.log(`keyboard: ${JSON.stringify(keyboard)}`);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(baseUrl, { waitUntil: 'networkidle' });
  await page.screenshot({ path: path.join(evidence, `${prefix}-desktop-1440.png`), fullPage: true });
} finally {
  await browser.close();
}
