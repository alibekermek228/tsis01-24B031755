# Exact-width and keyboard check

Date: 6 December 2026. Tool: bundled Playwright 1.62.1 driving installed local Google Chrome in headless mode against the local HTTP preview. Command: `node scripts/check-viewport.mjs`.

At viewport width 375 px, each language (`kk`, `ru`, `en`) produced `scrollWidth: 375` and matching `<html lang>`. The mobile menu opened (`aria-expanded=true`). Selecting Privacy changed the hash to `#privacy`, focused that section and kept scroll width at 375 px.

Using only Tab and Enter from a fresh page load, keyboard focus reached the menu with `:focus-visible`, opened it, then reached the Privacy link with `:focus-visible`. Enter reached and focused the Privacy section. The command exited 0. It did not submit the contact form or attempt mailto navigation. This is automated local verification, not an independent human test or hosted-site test. Full-page screenshots: docs/evidence/local-mobile-375.png and docs/evidence/local-desktop-1440.png.
