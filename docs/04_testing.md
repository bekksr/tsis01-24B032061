# Testing, security and quality

**Status:** the automated suite has been run on a local server and on the deployed site `https://24b032061.freedev.app/`, and the manual tests T-17 to T-20, including one with another person, were done on the deployed site (all 2026-12-05).

## Automated checks

- **Tool:** Playwright for Python 1.63.0 with Chromium, installed in a local virtual environment `.venv/` (not committed). Script: `tests/run_tests.py`.
- **Run:** `python3 -m http.server 8765 --directory src` in one terminal, then `python tests/run_tests.py --base http://localhost:8765/` in another. For the deployed site use `--base https://…`.
- **Output:** the script writes `docs/tests.csv` from what the browser actually did on the run date and saves one screenshot per test to `docs/evidence/tNN.png`. A test that crashes is recorded as FAIL.
- **Scope:** 16 automated tests (T-01 to T-16) and 4 manual tests (T-17 to T-20). Every acceptance criterion AC-01 to AC-06 is covered by at least one test.
- **Who ran it:** the AI coding agent (Claude Code, cloud session) at the student's request; the student reviewed the output.

### Results (2026-12-05)

`docs/tests.csv` holds the run against the deployed site. The local run is kept here for comparison.

| Test | AC | What is checked | Local `http://localhost:8765/` | Deployed `https://24b032061.freedev.app/` |
| --- | --- | --- | --- | --- |
| T-01 | AC-01 | 7 navigation links open the right page, current page marked | PASS | PASS |
| T-02 | AC-02 | RU: `html lang=ru`, Russian heading and title, button pressed | PASS | PASS |
| T-03 | AC-02 | KK: `html lang=kk`, Kazakh letters, title changes | PASS | PASS |
| T-04 | AC-02 | Language choice carries to the next page | PASS | PASS |
| T-05 | AC-02 | Title and meta description differ in kk, ru, en on all 7 pages | PASS | PASS |
| T-06 | AC-03 | Content pages have content; 8 external links are https, labelled, `rel=noopener` | PASS | PASS |
| T-07 | AC-04 | Empty form: three errors, no `mailto:` | PASS | PASS |
| T-08 | AC-04 | Invalid email: email error only | PASS | PASS |
| T-09 | AC-05 | Valid form in RU: no errors, Russian status, privacy block visible | PASS | PASS |
| T-10 | AC-06 | No horizontal scrolling at 375 px (7 pages × 3 languages) | PASS | PASS |
| T-11 | AC-06 | Skip link first, visible focus, form field focus, mobile menu by keyboard | PASS | PASS |
| T-12 | AC-06 | 0 images (none without alt), 3 form controls, all labelled | PASS | PASS |
| T-13 | — | No console errors, failed or foreign requests, `http://` or secret-like text | PASS | PASS |
| T-14 | — | All 7 pages over HTTPS with a valid certificate, no `http://` requests | not applicable | PASS |
| T-15 | — | Required `data-testid`, `data-section`, charset, viewport, title, `html lang` | PASS | PASS |
| T-16 | — | Storage blocked: language survives navigation; JavaScript off: English text readable | PASS | **FAIL** (JavaScript-off part, see D-10) |

Local: 15 PASS, 0 FAIL. Deployed: 15 PASS, 1 FAIL.

The deployed files were also compared with `src/` on 2026-12-05: all 7 HTML, 1 CSS and 4 JS files are served byte-for-byte identical, without a Content-Security-Policy header.

Test fix: the first run against the deployed site took screenshots before the 0.2 s button transition and the 0.5 s card reveal had finished, so `t04.png` showed the old button colour and no cards although the checks passed. `shot()` now waits 0.8 s; the results did not change.

Note: re-running `tests/run_tests.py` rewrites the automated rows of `tests.csv`, so the explanation added by hand to the T-16 row must then be added again.

Earlier, before the review fixes, an ad-hoc script (`tests/e2e_check.py`) found the defects D-01 to D-03 listed below.

## Manual user testing

Performed on the deployed site with one person other than the student (test T-19). The student also ran the manual tests T-17, T-18 and T-20 on the live site; their results are in `docs/tests.csv`.

| Date | Tester (first name or "friend", no private data) | Device and browser | Tasks given | What the tester found | Result |
| --- | --- | --- | --- | --- | --- |
| 2026-12-05 | Elvira | iPhone 15, Safari | Find where the student studies; switch the site to Kazakh, then Russian; find the projects; find the contact form and submit it empty | Everything worked; nothing she disliked | PASS |

Manual results by the student (2026-12-05): T-17 PASS (the Mail app opened with the correct recipient and a Russian subject and body), T-18 PASS (keyboard only, focus visible), T-20 FAIL (letters display correctly, but the Kazakh text names the wrong university, D-11; fixed and re-uploaded the same day).

## Defects and corrections

| ID | Defect | Found by | Status | Fix |
| --- | --- | --- | --- | --- |
| D-01 | Mobile menu did not open (class applied to the wrong element) | AI-run browser check | fixed | commit 8e2a043 (`styles.css`) |
| D-02 | Page titles and meta descriptions stayed English in KK and RU | AI-run browser check | fixed | commit 8e2a043 (`i18n.js`, `data-page` attribute) |
| D-03 | Form error for the wrong field was cleared while typing | AI-run browser check and code reading | fixed | commit 8e2a043 (`contact.js`) |
| D-04 | Language switch did not update the URL `?lang=` as designed | code reading | fixed | commit 8e2a043 (`i18n.js`) |
| D-05 | Links never received `?lang=` when storage was blocked (check used the resolved URL) | code reading | fixed | commit 8e2a043 (`i18n.js`) |
| D-06 | RU text for Algorithms and Data Structures used the English phrase "Computer Science" | dictionary comparison | fixed | commit 8e2a043 (`translations.js`) |
| D-07 | KK tagline used a different term ("Деректер жүйелері") from the rest of the site ("ақпараттық жүйелер") | dictionary review | fixed | commit 8e2a043 (`translations.js`) |
| D-08 | Heading levels skip from h1 to h3; form field focus is border-only; some aria-labels stay English | agentic review | fixed (R-06 to R-08 in `05_ai_review.md`) | commits 9154add, 97896c4, 7a03b98 |
| D-09 | On a first visit, when nothing was saved yet, `i18n.js` treated the empty storage as blocked storage and rewrote the internal links with `?lang=`; links with a `#anchor` were skipped by this fallback | `tests/run_tests.py` in the AI chat (`ai/exchange-03.md`) | fixed | commit 83cfbef (`i18n.js`, `storageWorks()`) |
| D-10 | On the deployed site, with JavaScript disabled, the visitor sees only the host's message "This site requires Javascript to work" instead of the English page. InfinityFree's free plan sends a JavaScript cookie check (`/aes.js`) before serving any page. | automated test T-16 on the deployed site | known limitation, not fixable on this hosting plan | — (the site itself passes T-16 locally) |
| D-11 | The Kazakh text calls the university "ҚазҰТУ", which is the abbreviation of a different university; KBTU in Kazakh is ҚБТУ (Қазақстан-Британ техникалық университеті). Four keys are affected: `home.intro`, `home.card.education.text`, `education.description`, `education.university.title`. The error came from the generated translation. | student, manual test T-20 on phone and laptop | fixed; deployed file re-uploaded and checked on 2026-12-05 | commit eb79a0d (`translations.js`) |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** verified on 2026-12-05. T-14 opened all 7 pages at `https://24b032061.freedev.app/` with a valid certificate and recorded no `http://` request; the browser shows "connection is secure". T-13 found no request to another domain, and a search of `src/` finds no `http://` reference.
- **Input validation:** the contact form uses `novalidate` with its own checks: name and message must be non-empty, email must match a basic pattern. On invalid input the error messages are shown, the first invalid field receives focus, and the code returns before building the `mailto:` link. The messages are translated. The visitor's input is only URL-encoded into the `mailto:` link and never written into the page as HTML.
- **Secrets:** checked on 2026-12-05. `grep -rniE "password|token|secret|api[_-]?key"` over the working copy and `git log -p --all` over the whole history found only policy text (README, AGENTS, requirements, privacy assessment) and the CSS term "design tokens"; no key, token, password or login. Two files removed in the history (`package-lock.json`, empty; `.bolt/memory.md`, design notes) contain no secrets. T-13 scans `src/` for secret-like assignments on every run. Hosting and FTP credentials are never committed.
- **Authentication:** none. The site has no accounts, no backend and no stored visitor data (`has_auth` is false in `submission.json`).
- **Failure handling:** every `localStorage` access is wrapped in `try/catch`. When storage is blocked, internal links carry the language in `?lang=`; T-16 confirmed that after choosing RU with storage blocked, the next page opens in Russian. The HTML contains the English text, so the page stays readable without JavaScript; T-16 confirmed this locally. On the deployed site this does not hold, because the host itself requires JavaScript (D-10). A form error never builds the `mailto:` link (T-07, T-08).
- **Backup:** the source is in a public GitHub repository and in a local clone, and the first generated version also exists in the Bolt.new project. The release will be tagged `v1.0`.
