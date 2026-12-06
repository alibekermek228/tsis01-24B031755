# Deployment and launch

## Hosting platforms (all must use HTTPS)

The source is public at https://github.com/alibekermek228/tsis01-24B031755. The required production host is InfinityFree. Its account and free subdomain are being created by the student; no production upload or HTTPS check is claimed yet. Project links use HTTPS.

## Public URL

Pending the student's InfinityFree signup and a verified upload of the contents of src/ to htdocs.

## Release tag

v1.0 will be created only after the five submission files, submission.json, deployment and hosted checks are final. Record the full SHA with `git rev-parse v1.0` and enter that exact value in Microsoft Forms.

## Launch date

Pending. The local prototype and public source repository were prepared on 6 December 2026.

## Screenshots

The local browser test is recorded in docs/evidence/local-browser-log.md. Local screenshots at 375 px and 1440 px are in docs/evidence/. Hosted screenshots are pending.

## Checks on hosted site

After upload, verify home load over HTTPS, all three language buttons and `<html lang>`, all eight sections, desktop and 375 px mobile, portrait, project links, keyboard focus and contact validation. Document actual outcomes in docs/tests.csv. A second person's manual test and normal-browser mailto draft check remain pending.

## Hosting limitations

The contact form opens the visitor's mail application; it has no server endpoint. The controlled browser blocks mailto navigation, so this step requires a normal-browser test. Do not publish hosting credentials or private screenshots.

