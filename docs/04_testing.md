# Testing, security and quality

## Automated checks

On 6 December 2026, `node scripts/check.mjs` passed: three dictionaries with identical keys, 94 translation references, eight required data-section markers, language/menu markers, metadata, local assets and no insecure CSS/HTML resource. `node --check` passed for both JavaScript modules.

## Manual user testing

The site has been inspected in the in-app browser at 618 px width by the authoring agent, including all language switches, mobile navigation and form error states. Chrome and Microsoft Edge checks at exactly 375 px exercised the language switch, mobile menu and keyboard-only route to Privacy; both passed. After deployment, a hosted Chrome run repeated the three languages, 375 px overflow check, menu and keyboard route, and a desktop observation. A separate reviewer then checked the public site on an iPhone 17 in Safari and reported clean layout, smooth scrolling, fast loading and seamless language switching. The final source and hosted page contain no personal portrait or recruiter message. See tests.csv and docs/evidence/. A valid mailto submission could not be completed in the controlled browser because browser security policy blocked the external protocol. That case is FAIL until a normal browser test succeeds.

## Defects and corrections

1. Long Kazakh heading caused 664 px scroll width at a 618 px viewport. CSS font sizing and wrapping changed; recheck measured 603 px scroll width.
2. Some navigation/accessibility labels were initially English after switching language. Translated aria labels and footer link.
3. Anchor navigation left keyboard focus on the menu button. Focusing the destination section after selection fixed this.
4. Contact validation did not mark or focus the invalid field and relied on HTML maxlength for two lengths. Added explicit checks and aria-invalid focus feedback.

## HTTPS, input validation, secrets, authentication, failure handling, backup

The repository contains no application credential or API key. The site makes no API requests and uses no auth or server-side visitor storage. Validation trims and checks three contact fields, rejects malformed email and length overruns, then constructs a mailto URL with encoded subject/body. User-provided text is never assigned to innerHTML. The email-client limitation is described on the page and direct links remain available. The public source repository is a backup. The same `src/` files are deployed at the InfinityFree HTTPS URL; deployment evidence is in hosted-check.md.

Traceability: every AC-01 through AC-12 appears in tests.csv. PASS indicates an observed result; FAIL means an unmet or unverified criterion, never a simulated success. Twenty of twenty-one tests pass; only the valid mailto draft remains open. The local and hosted DOMContentLoaded measurements are observations, not guarantees for every network.

