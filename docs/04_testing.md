# Testing, security and quality

**Status:** partly complete. The automated suite has been run on a local server (2026-12-05) and all applicable tests pass. Checks on the deployed HTTPS site and manual testing with another person have **not** been done yet.

## Automated checks

- **Tool:** Playwright for Python 1.63.0 with Chromium, installed in a local virtual environment `.venv/` (not committed). Script: `tests/run_tests.py`.
- **Run:** `python3 -m http.server 8765 --directory src` in one terminal, then `python tests/run_tests.py --base http://localhost:8765/` in another. For the deployed site use `--base https://…`.
- **Output:** the script writes `docs/tests.csv` from what the browser actually did on the run date and saves one screenshot per test to `docs/evidence/tNN.png`. A test that crashes is recorded as FAIL.
- **Scope:** 16 automated tests (T-01 to T-16) and 4 manual tests (T-17 to T-20). Every acceptance criterion AC-01 to AC-06 is covered by at least one test.
- **Who ran it:** the AI coding agent (Claude Code, cloud session) at the student's request; the student reviewed the output.

### Results of the local run (2026-12-05, `http://localhost:8765/`)

| Test | AC | What is checked | Result |
| --- | --- | --- | --- |
| T-01 | AC-01 | 7 navigation links open the right page, current page marked | PASS |
| T-02 | AC-02 | RU: `html lang=ru`, Russian heading and title, button pressed | PASS |
| T-03 | AC-02 | KK: `html lang=kk`, Kazakh letters, title changes | PASS |
| T-04 | AC-02 | Language choice carries to the next page | PASS |
| T-05 | AC-02 | Title and meta description differ in kk, ru, en on all 7 pages | PASS |
| T-06 | AC-03 | Content pages have content; 8 external links are https, labelled, `rel=noopener` | PASS |
| T-07 | AC-04 | Empty form: three errors, no `mailto:` | PASS |
| T-08 | AC-04 | Invalid email: email error only | PASS |
| T-09 | AC-05 | Valid form in RU: no errors, Russian status, privacy block visible | PASS |
| T-10 | AC-06 | No horizontal scrolling at 375 px (7 pages × 3 languages) | PASS |
| T-11 | AC-06 | Skip link first, visible focus, form field focus, mobile menu by keyboard | PASS |
| T-12 | AC-06 | 0 images (none without alt), 3 form controls, all labelled | PASS |
| T-13 | — | No console errors, failed or foreign requests, `http://` or secret-like text | PASS |
| T-14 | — | HTTPS on the deployed site | not run (needs the deployed URL) |
| T-15 | — | Required `data-testid`, `data-section`, charset, viewport, title, `html lang` | PASS |
| T-16 | — | Storage blocked: language survives navigation; JavaScript off: English text readable | PASS |

Total: 15 PASS, 0 FAIL, 1 not run. Details and screenshots: `docs/tests.csv`, `docs/evidence/`.

Earlier, before the review fixes, an ad-hoc script (`tests/e2e_check.py`) found the defects D-01 to D-03 listed below.

**Still to do:** run the suite against the deployed HTTPS URL (T-14 and a re-run of all others) and perform the manual tests T-17 to T-20.

## Manual user testing

Not yet performed. Requirement: at least one person other than the student tests the site.

| Date | Tester (first name or "friend", no private data) | Device and browser | Tasks given | What the tester found | Result |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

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
| D-09 | When storage worked but no language was saved yet (first visit), internal links still received `?lang=`; links with a `#anchor` were skipped by the fallback | local development (fix supplied by the student) | fixed | commit 83cfbef (`i18n.js`, `storageWorks()`) |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** not yet verified on the hosted URL (T-14). Locally, T-13 confirmed that no page loads anything over `http://` or from another domain, and a search of `src/` finds no `http://` reference.
- **Input validation:** the contact form uses `novalidate` with its own checks: name and message must be non-empty, email must match a basic pattern. On invalid input the error messages are shown, the first invalid field receives focus, and the code returns before building the `mailto:` link. The messages are translated. The visitor's input is only URL-encoded into the `mailto:` link and never written into the page as HTML.
- **Secrets:** checked on 2026-12-05. `grep -rniE "password|token|secret|api[_-]?key"` over the working copy and `git log -p --all` over the whole history found only policy text (README, AGENTS, requirements, privacy assessment) and the CSS term "design tokens"; no key, token, password or login. Two files removed in the history (`package-lock.json`, empty; `.bolt/memory.md`, design notes) contain no secrets. T-13 scans `src/` for secret-like assignments on every run. Hosting and FTP credentials are never committed.
- **Authentication:** none. The site has no accounts, no backend and no stored visitor data (`has_auth` is false in `submission.json`).
- **Failure handling:** every `localStorage` access is wrapped in `try/catch`. When storage is blocked, internal links carry the language in `?lang=`; T-16 confirmed that after choosing RU with storage blocked, the next page opens in Russian. The HTML contains the English text, so the page stays readable without JavaScript; T-16 confirmed the heading and navigation are visible with JavaScript disabled. A form error never builds the `mailto:` link (T-07, T-08).
- **Backup:** the source is in a public GitHub repository and in a local clone, and the first generated version also exists in the Bolt.new project. The release will be tagged `v1.0`.
