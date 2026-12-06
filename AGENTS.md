# Repository instructions

## Scope

Maintain the personal portfolio and traceable TSIS evidence. Keep public claims tied to Alibek's supplied information or verifiable public project sources.

## Commands

- Serve: `python -m http.server 4175 --directory src`
- Syntax: `node --check src/app.js` and `node --check src/content.js`
- Inspect: open the local and published site in a real browser at desktop and 375px.

## Conventions

Use UTF-8. Put website assets in src/ only. Keep all translations in src/content.js with identical keys. Use semantic HTML and textContent for user-facing updates. Do not add secrets or private data. Use exact test markers described by the guide.

## Acceptance criteria

Every AC in docs/requirements.csv must map to at least one executed test in docs/tests.csv. All three languages, links, menu, contact validation, focus and HTTPS deployment must be verified before v1.0.
