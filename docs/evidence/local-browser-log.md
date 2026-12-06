# Local browser observations - 6 December 2026

Local URL: http://127.0.0.1:4175/ (development only; not a public submitted URL).

- Kazakh, Russian and English buttons changed the page title, main copy, html lang and aria-pressed state; the #projects anchor stayed intact.
- Mobile menu opened and selecting Projects changed the hash to #projects, closed the menu and focused the destination section.
- At observed browser innerWidth 618 px, initial document scrollWidth was 664 px because the Kazakh Activities heading overflowed. After the CSS change, innerWidth remained 618 px and scrollWidth was 603 px; no heading overflowed.
- Empty contact form displayed the Kazakh required-fields message, marked contact-name invalid and focused it.
- Nonempty form with invalid email displayed the Kazakh email error, marked contact-email invalid and focused it.
- Valid mailto activation was blocked by the browser security policy. It was not retried or counted as passing.
- Portrait completed loading and its Kazakh alt text was present. Education, four subjects, projects and privacy text were present in the accessibility tree.
- The contact section has visible focus behavior in code, but a full keyboard-only human walk has not been performed. No claim is made for exact 375 px width or a second browser.
- Automated source check: PASS: 3 languages, 99 translation references, 8 sections, selectors, metadata and source checks.

This log records observed facts, not a screenshot. Hosted-site evidence will be added after InfinityFree deployment.
