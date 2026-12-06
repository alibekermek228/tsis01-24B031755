# Deployment and launch

## Hosting platforms (all must use HTTPS)

The source is public at https://github.com/alibekermek228/tsis01-24B031755. The required production host is InfinityFree. The free subdomain `alibek-ermek.nfy.fyi` is active and the same `src/` files are uploaded to its `htdocs` directory. Project links use HTTPS.

## Public URL

https://alibek-ermek.nfy.fyi/

## Release tag

Release tag: v1.0 is the final release tag for the verified submission. Record its full SHA with `git rev-parse v1.0` and enter that exact value in Microsoft Forms.

## Launch date

6 December 2026. The local prototype, public repository and InfinityFree deployment were prepared on this date.

## Screenshots

The local browser test is recorded in docs/evidence/local-browser-log.md. Local screenshots at 375 px and 1440 px are in docs/evidence/. Hosted verification is recorded in docs/evidence/hosted-check.md; the hosted 375 px screenshot is `docs/evidence/hosted-mobile-375.png`.

## Checks on hosted site

The hosted check verified home load over HTTPS, all three language buttons and `<html lang>`, all eight sections, desktop and 375 px mobile, project links, keyboard focus and the absence of removed personal content. Outcomes are in docs/tests.csv and docs/evidence/hosted-check.md. The iPhone 17 Safari review and normal-browser mail draft confirmation are recorded in docs/evidence/.

## Hosting limitations

The contact form opens the visitor's mail application; it has no server endpoint. The controlled browser blocks mailto navigation, while the normal-browser draft confirmation is recorded in docs/evidence/mailto-manual-check.md. Do not publish hosting credentials or private screenshots.

