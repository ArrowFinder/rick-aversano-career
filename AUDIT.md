# Responsive and deployment audit

## Scope

All six public pages: overview, UCLA, CSC, AMGI, career journey, and About.

## Fixes

- Fluid overview heading prevents horizontal overflow at 320 px.
- Mobile navigation uses two consistent rows and 44 px minimum tap targets.
- Header height adapts at tablet widths; footer and continuation links wrap safely.
- Timeline anchor offsets account for the 260 px sticky panel. On short phone viewports the panel is not sticky.
- Logo descriptions are clamped to both screen edges, including single-logo rows.
- Carousel and timeline images load as needed, with the next image prepared in advance.
- Vertical touch scrolling no longer accidentally advances the image carousel.
- Below-fold studio photo is lazy-loaded. Video downloads remain user-initiated (`preload="none"`).

## Verification

- Browser-rendered previews at 320, 390 and 768 px widths, 850 px height.
- Additional checks at 375, 844 and 1440 px widths, 390 px height, plus full desktop visual review.
- No document-level horizontal overflow across the six pages at those widths.
- All 37 partner descriptions opened and stayed on screen at 320 px; Escape dismissed them.
- All nine timeline chapter links selected the corresponding year and image at phone and tablet widths.
- Carousel next/pause behavior checked in browser; no site-origin JavaScript errors observed.
- All rendered pages have one main landmark and one h1; all image elements have alt attributes.
- `node scripts/audit-site.mjs` validates 196 local asset/link references, anchor targets, unique IDs, and the nine timeline chapters.
- JavaScript syntax checks and `git diff --check` pass.

These are browser-based responsive checks, not physical iOS/Android device certification or a complete WCAG assessment. Partner artwork quality remains dependent on the supplied/source logos.
