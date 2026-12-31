# Rick Aversano — Interactive career website

A first visual version of an interactive executive résumé. Five pages: overview, UCLA, Rose Bowl / CSC, AMGI, and About.

## Preview

```sh
python3 -m http.server 8080 --directory dist
```

Open http://localhost:8080. No build or dependencies required. Content and layout live in `dist/app.js`; presentation lives in `dist/styles.css`. Each chapter has its own URL and all navigation works on GitHub Pages under a repository subpath.

## Content provenance

Narratives and responsibilities are adapted from Rick’s selected source, RA Resume 6.25.26.docx. The later September 2026 AMGI end date is retained from the existing December résumé draft; the June document predates that departure and says Present. Dates and metrics need Rick’s final review before using the site in applications. No phone, email, private project data, invented testimonials, or P&L ownership claims are included. Illustrations are original abstract CSS compositions, not venue maps or employer logos. This is a personal website, not an employer-affiliated site.

## Next pass

- Review dates, metrics, and wording against the approved master résumé.
- Add approved photography, selected career stories, and a final résumé PDF.
- Refine chapter interactions after visual feedback.

## Hosting

Live site: https://rlaops.com/ (www redirects to the primary domain). Dynadot DNS points to GitHub Pages.

GitHub Actions publishes `dist` to GitHub Pages after each push to main. Enable Pages with GitHub Actions as the build source. Fonts use Google Fonts with local fallbacks. There are no analytics or tracking scripts.
