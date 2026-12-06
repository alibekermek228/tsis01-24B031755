# Hosted verification

Date: 6 December 2026. Public URL: https://alibek-ermek.nfy.fyi/

The deployed `src/` contents were uploaded to the InfinityFree `htdocs` directory. A normal HTTPS page load returned the portfolio title and the hosted page uses no insecure CSS, script or image URL. The final page contains no personal image or recruiter message.

The hosted Chrome run used a 375 × 812 viewport. Kazakh, Russian and English each set the expected `html lang` value and measured `scrollWidth: 375` with no horizontal overflow. The mobile menu opened, the Privacy link moved focus to the destination section, and the keyboard-only route reached the same section. A desktop browser observation at 1280 px loaded the title, eight navigation destinations, project cards and contact form.

The latest hosted 375 px run measured DOMContentLoaded at 930 ms. This is an observation for this browser run, not a guarantee for every network.

A later full audit rerun with the cache-busted asset URL also passed all language, overflow, menu and keyboard checks; it measured 1006 ms. Its screenshots are `audit-hosted-mobile-375.png` and `audit-hosted-desktop-1440.png`.

This log covers the hosted automated checks. The separate iPhone 17 Safari review is recorded in `manual-phone-test.md`, and the normal-browser mail draft confirmation is recorded in `mailto-manual-check.md`.
