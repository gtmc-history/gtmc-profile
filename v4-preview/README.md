# GTMC v4.0 — Night Studio (development preview)

Approved design direction: dark charcoal background, restrained lime accent, bold Korean sans-serif typography, project gallery and category filters.

## Preview
Open `index.html` from this folder. This is a dependency-free static website: six HTML pages, shared CSS, shared JavaScript. No build command or API key is required. The existing production website and v3 source remain unchanged.

- index.html: homepage and interactive project gallery
- projects.html: public project directory
- research.html: classroom research and evidence
- talks.html: talks, workshops and public materials
- about.html: teaching career and professional activity
- card.html: digital contact card

Design sources:
- Figma: https://www.figma.com/design/2KF0YFppqvX6OukvggwD2B?node-id=3-2
- MagicPath: https://www.magicpath.ai/files/480972468006301696 (component 480999575893712896, revision 480999575893712897)
- CSS derived from approved MagicPath prototype; React interactions translated into native HTML/JS, with independent detail routes and improved menu keyboard handling.

## Checks performed
- All six HTML pages: simple static tag-balance check, unique IDs, one H1 per page.
- 86 internal references (href/src) checked for existing files/anchors. No missing target detected.
- Five featured project entries, four categories, plus All. Filtering code is implemented but has not been exercised in the actual browser for this revision.
- Core text/background WCAG contrast ratios: body 17.31:1; muted 7.83:1; accent 16.01:1; panel muted 7.89:1; accent button 15.31:1. These are selected color-pair calculations, not an accessibility audit.
- main/index.html blob unchanged: 7a8d43d9b4123789294ef108a9e85be1b12f4a36.

## Release gates
1. Browser-render the exact development files on desktop/mobile; test category filters, all menu routes, keyboard focus, escape/outside click, all legacy fragments, reduced motion, contrast and overflow. Browser capture was blocked by the execution environment's GitHub DNS restriction.
2. Confirm live external links (including games, checker, workshop and vCard). Public original repositories were checked earlier; live hosted endpoints could not be opened in the current web environment.
3. Replace or supplement clearly labeled concept covers with actual public project screenshots, with no student or school-internal data. No private repository contents are included.
4. Confirm publication scope, dates and evidence for recent research, training, and current-year activities. Distinguish first-semester question counts from later Q-RISE work; do not claim a causal effect.
5. Preserve existing /card/, print assets, vCard, CNAME and other published paths; configure metadata and canonical URLs, remove noindex only after deployment approval, and verify rollback.

Do not merge or change the live site until review. Preview contains noindex but is in a public source repository, so it must not contain confidential data.

## v4.1 update — 2026-12-08
- Added three publicly sourced history-learning project entries; source links only, not a guarantee of live availability or public classroom-use suitability.
- Added second-semester Q–RISE scope; the 1,785 figure remains explicitly the first-semester total submission count, not a Q–RISE outcome.
- Refined narrow screens, keyboard focus, no-JavaScript navigation and contact-card branding.
- Static validation: 86 internal references checked, 0 detected errors.
- Added test_browser.py and a branch-scoped, non-deploying GitHub Actions workflow. It tests 30 page/viewport combinations, mobile menus, five filter states, legacy links, navigation and no-JavaScript mode. Public link checks report status only. No external screenshots will be archived before manual review.
- The first workflow commit returned no run records at the time of checking; actual Chromium pass/fail remains unverified. No production deployment has been performed.

## v4.2 browser verification — PASS
- GitHub Actions #12: https://github.com/gtmc-history/gtmc-profile/actions/runs/48043962296 (commit 5ca0035e89a386b9263108981b488359b1c5af21).
- 30 page/viewport combinations: zero horizontal overflow and page JavaScript errors. Five category filters, 12 legacy fragments, mobile menu, focus restoration, route navigation, and no-JS smoke tests passed. Four public landing pages returned HTTP 200; this does not prove full application functionality.
- Twelve screenshots and JSON report archived in artifact 16160158192 (expires 2026-12-15).
- Visual inspection of desktop captures prompted v4.3: relax Korean headline tracking and shorten hero spacing. New CSS commit 258ce962c07e5dfc86c42a07bbd81811d93f696f requires a fresh browser run. Prior screenshots represent v4.2, not the updated CSS.
- Production remains untouched; do not publish before approval. Keep original card/ and print assets and vCard, CNAME and favicon; migrate only the reviewed page files with production metadata in a separate release branch.
