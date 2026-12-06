# TSIS 01 - Alibek Yermekuly

Student: Yermekuly Alibek, 24B031755. Group: Tue, 16 - 19.

An original responsive personal portfolio in Kazakh, Russian and English, with public project evidence and a local-only mailto contact form.

## Links

- Repository: https://github.com/alibekermek228/tsis01-24B031755
- Public InfinityFree site: recorded in submission.json and submission/04_Demo.txt after deployment
- Source projects: https://github.com/alibekermek228/download-service and https://github.com/alibekermek228/NomadTrips

## Run and verify

Serve src/ with any static server, for example `python -m http.server 4175 --directory src`, then open http://localhost:4175. A static server is required because app.js imports content.js as an ES module.

Use `node --check src/app.js` and `node --check src/content.js` for syntax. The manual and automated test results are recorded in docs/tests.csv and docs/04_testing.md. Before release, check the HTTPS InfinityFree URL at desktop and 375px widths in all three languages.

## Repository map

- src/: exactly the website files uploaded to InfinityFree htdocs
- docs/: requirements, design, diagrams, tests, review, deployment and evidence
- ai/: complete recorded AI exchanges
- submission/: report, source links, AI evidence, demo details and presentation
- submission.json: machine-readable final release metadata

No private accounts or credentials are used by the site. Do not commit passwords, tokens, private photos, grades or test logins. External links use HTTPS.
