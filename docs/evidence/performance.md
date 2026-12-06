# Local load timing

Date: 6 December 2026. On a 375 px local preview, the Playwright-driven Chrome run measured 36 ms to `DOMContentLoaded`; a repeat in Microsoft Edge measured 43 ms. Both are below the NFR-05 local threshold of 3 seconds. `scripts/check-viewport.mjs` reads the Navigation Timing entry and fails if the value exceeds the threshold.

The site loads its CSS, ES modules and portrait from local files and has no runtime CDN or framework dependency. These numbers are local machine observations, not estimates for a slow connection or the InfinityFree host. Production load behavior still needs to be checked after deployment.
