# AI workflow and agentic review

## Context given to the agent

The reviewer inspected the requirements CSV, the one-page architecture, three-language dictionary, HTML markers, CSS and contact logic. Scope: requirements, security, accessibility and maintainability. Important claims were checked against actual source and browser behavior.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Translate remaining aria labels and footer navigation | accepted | English fragments remained after language switching | src/content.js, src/index.html, T-01 to T-03 |
| R-02 | Make in-page navigation move keyboard focus to its destination | accepted | Menu closed and scrolled but focus initially stayed on its button | src/app.js, T-04 |
| R-03 | Add explicit contact length checks and focus/aria-invalid feedback | accepted | HTML maxlength alone does not cover programmatically assigned values; errors needed a focus target | src/app.js, src/style.css, T-10 and T-11 |
| R-04 | State that the contact form sends messages to a site server | corrected | Source shows mailto navigation only; no fetch or server endpoint; wording was changed to explain local draft behavior | src/app.js, src/content.js, T-12 |
| R-05 | Add a login to protect contact details | rejected | Public professional contact is intentional; auth creates accounts and secrets outside this portfolio's scope | docs/01_requirements.md, docs/02_content_privacy.md |
| R-06 | Reduce long mobile headings | accepted | Kazakh heading caused 664 px scrollWidth at 618 px viewport | src/style.css, T-05 |

The controlled browser blocked the valid mailto test, but the student later confirmed the draft opened in a normal browser; T-12 is therefore PASS with evidence in docs/evidence/mailto-manual-check.md.
