# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan), subdomain `24b032061.freedev.app` | Static hosting of the website (`src/` uploaded to `htdocs`) | yes, valid certificate (T-14, browser shows "connection is secure") |
| GitHub | Public source repository `https://github.com/bekksr/tsis01-24B032061` | yes |
| Bolt.new | Vibe-coding platform that generated the first version: `https://bolt.new/~/github-jlugepj3` | yes |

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
