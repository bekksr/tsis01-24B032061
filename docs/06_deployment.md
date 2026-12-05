# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan), subdomain `24b032061.freedev.app` | Static hosting of the website (`src/` uploaded to `htdocs`) | yes, valid certificate (T-14, browser shows "connection is secure") |
| GitHub | Public source repository `https://github.com/bekksr/tsis01-24B032061` | yes |
| Bolt.new | Vibe-coding platform that generated the first version; public copy of the project published by Bolt: `https://bekksr-tsis01-24b032-rdbt.bolt.host` | yes |

## Public URL

https://24b032061.freedev.app/

## Release tag

`v1.0` (created at release; the commit SHA is given in the submission form).

## Launch date

2026-12-05. The domain was created in the InfinityFree panel and the contents of `src/` were uploaded to `htdocs` through the File Manager ("Upload & Unzip" of a ZIP with `index.html` at its root) on the same day.

## Screenshots

- `docs/evidence/deploy_desktop_ru.webp` — home page on a laptop, Russian.
- `docs/evidence/deploy_mobile_en.webp` — home page on an iPhone, English.
- `docs/evidence/t20_kk_mobile.webp` — home page on an iPhone, Kazakh.
- `docs/evidence/t01.png` … `t16.png` — screenshots from the automated run against the deployed site.

## Checks on hosted site

All on 2026-12-05 (details in `docs/04_testing.md` and `docs/tests.csv`):

- Automated suite `tests/run_tests.py --base https://24b032061.freedev.app/`: T-01 to T-15 PASS, T-16 FAIL (see limitations).
- T-14: all 7 pages load over HTTPS with a valid certificate and no `http://` request.
- The 7 HTML, 1 CSS and 4 JS files served by the host were compared with `src/`: identical, nothing injected.
- Manual tests in all three languages on a laptop and a phone: T-17 (email handoff) PASS, T-18 (keyboard) PASS, T-19 (another person, iPhone 15, Safari) PASS, T-20 (Kazakh text on a phone) FAIL because of the wrong university name, D-11. After the fix `assets/js/translations.js` was uploaded again; the deployed file was compared with `src/` (identical) and the automated suite was re-run with the same results (T-01 to T-15 PASS, T-16 FAIL).

## Hosting limitations

- The free plan answers every first visit with a JavaScript cookie check (`/aes.js`). With JavaScript disabled the visitor sees only "This site requires Javascript to work", not the English fallback text (D-10, T-16).
- The host shows a warning that a new domain can take up to 72 hours to be reachable everywhere because of DNS caching; on launch day the site already opened on a laptop and a phone.
- Uploading is manual (File Manager); every change in `src/` has to be uploaded again.

## Bolt.new published copy

The Bolt.new workspace (`https://bolt.new/~/github-jlugepj3`) opens only for its owner, so the project was also published from Bolt to `https://bekksr-tsis01-24b032-rdbt.bolt.host` on 2026-12-06 (UTC+5). For this Bolt added `package.json` and `scripts/build.mjs` (commit `f6748f0`); the script only copies `src/` to `dist/` and has no dependencies. The graded website is the InfinityFree site above.

Checks on the Bolt copy on 2026-12-06 (UTC+5):

- The CSS and JS files are identical to `src/`. Bolt rewrites the HTML when publishing: links become `/education` instead of `education.html`, and it adds its own badge script `https://bolt.new/badge.js` and preview-image meta tags.
- Navigation through all 7 pages works; language switching, form validation, 375 px layout, keyboard focus, labels, HTTPS and the required markers pass (T-02 to T-12, T-14, T-15 run against this copy; results not stored in `docs/tests.csv`).
- Because of the injected badge script the copy does not meet the "no external scripts" rule (T-13 FAIL there). This cannot be changed from the repository, so the InfinityFree site remains the official one.
