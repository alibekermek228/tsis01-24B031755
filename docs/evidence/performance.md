# Local load timing

Date: 6 December 2026. On a 375 px local preview, the Playwright-driven Chrome run measured 36 ms to `DOMContentLoaded`; a repeat in Microsoft Edge measured 43 ms. Both are below the NFR-05 local threshold of 3 seconds. `scripts/check-viewport.mjs` reads the Navigation Timing entry and fails if the value exceeds the threshold.

The site loads its CSS, ES modules and portrait from local files and has no runtime CDN or framework dependency. These numbers are local machine observations, not estimates for a slow connection. The hosted 375 px Chrome run measured 916 ms to `DOMContentLoaded`; this is recorded as an observation rather than a guarantee for every network.
