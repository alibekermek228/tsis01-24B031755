# Second-browser compatibility check

Date: 6 December 2026. Browser: installed Microsoft Edge driven by bundled Playwright 1.62.1. Command: set `CHECK_BROWSER_EXE` to the Edge executable and `CHECK_BROWSER_PREFIX=edge`, then run `node scripts/check-viewport.mjs`.

At 375 px, Edge reported `scrollWidth: 375` after switching to Kazakh, Russian and English; `<html lang>` matched each selection. The mobile menu opened, Privacy navigation changed the hash and focused the section. From a fresh load, Tab and Enter reached the menu and Privacy link with visible keyboard focus, then focused the Privacy section. The command exited 0.

Screenshots: docs/evidence/edge-mobile-375.png and docs/evidence/edge-desktop-1440.png. This is local automated compatibility testing, not a hosted-site or independent human result. Chrome observations are in docs/evidence/viewport-keyboard.md.
