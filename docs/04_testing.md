# Testing, security and quality

## Automated checks

On 6 December 2026, `node scripts/check.mjs` passed: three dictionaries with identical keys, 99 translation references, eight required data-section markers, language/menu markers, metadata, local assets and no insecure CSS/HTML resource. `node --check` passed for both JavaScript modules.

## Manual user testing

The site has been inspected in the in-app browser at 618 px width by the authoring agent, including all language switches, mobile navigation, form error states and image loading. A second local check used Chrome at exactly 375 px and exercised the language switch, mobile menu and keyboard-only route to Privacy; it passed. The same check passed in Microsoft Edge, giving a second-browser compatibility observation. A separate human tester is still required by the brief; no such result is claimed yet. See tests.csv and the logs in docs/evidence/. A valid mailto submission could not be completed in the controlled browser because browser security policy blocked the external protocol. That case is FAIL until a normal browser test succeeds. T-19 and T-20 require the public InfinityFree URL and cannot be completed before account creation and upload.

## Defects and corrections

1. Long Kazakh heading caused 664 px scroll width at a 618 px viewport. CSS font sizing and wrapping changed; recheck measured 603 px scroll width.
2. Some navigation/accessibility labels were initially English after switching language. Translated aria labels, portrait alt, caption and footer link.
3. Anchor navigation left keyboard focus on the menu button. Focusing the destination section after selection fixed this.
4. Contact validation did not mark or focus the invalid field and relied on HTML maxlength for two lengths. Added explicit checks and aria-invalid focus feedback.

## HTTPS, input validation, secrets, authentication, failure handling, backup

The repository contains no application credential or API key. The site makes no API requests and uses no auth or server-side visitor storage. Validation trims and checks three contact fields, rejects malformed email and length overruns, then constructs a mailto URL with encoded subject/body. User-provided text is never assigned to innerHTML. The email-client limitation is described on the page and direct links remain available. The public source repository is a backup. Final HTTPS deployment and hosted-asset checks remain pending until the InfinityFree account is ready.

Traceability: every AC-01 through AC-12 appears in tests.csv. PASS indicates an observed result; FAIL means an unmet or unverified criterion, never a simulated success. Sixteen of twenty tests pass. The valid mailto draft, independent human test and two hosted-site tests remain open. The local DOMContentLoaded measurement is not a hosted network benchmark.

