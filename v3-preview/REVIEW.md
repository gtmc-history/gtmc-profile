# GTMC v3.2 — review notes (2026-12-08)

This is an isolated preview in `v3-preview/`, not the production site. Do not merge/deploy to the root without review.

## Scope
- Six HTML pages, shared CSS; consistent navigation; project-category shortcuts and open-resource links.
- Research counts distinguish total submissions (1,785) from valid questions (1,240) as reported in prior public materials. No causal impact claim.
- Public source repositories checked for history4cut, NEWSROOM 1945, bokjeong-checker, and hilearning-ai-assessment-workshop.
- No content or source from private internal assessment repositories copied into this public preview.

## Checks
- Static tag-balance and relative link/anchor checks: 6 HTML pages, 99 internal references, no missing targets found.
- Main HTML and CSS reconstructed locally and verified against Git blob hashes (58048d2f314debcf67fa5693c374ba38e2d47819 / 2af351d1c01dcd214b5cbbacf05a1f55ca4b479d).
- Chromium: main page rendered using the exact source with stylesheet inlined for local test; widths 320, 390, 768, 1024, 1440 CSS px. No horizontal overflow or JS errors; mobile menu opened and Escape closed it at 320 and 390 px.
- Desktop and mobile captures visually inspected.
- The hosted external URLs could not be opened by this environment. Repository source existence does not prove hosted service availability.

## Before production
- Verify all live links and full-page browser behavior on all six pages.
- Add actual project screenshots (no student identities or school-internal records).
- Confirm publication scope and exact dates for second-semester research, recent December training, and external activities.
- Review typography and accessibility (keyboard traversal, contrast, assistive technologies), preserve existing card / print / vCard links and legacy anchors.
- Plan root deployment, canonical/OG metadata and redirects; preview uses noindex. Do not replace main until approved.
