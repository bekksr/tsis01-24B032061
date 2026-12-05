# Testing, security and quality

**Status:** partly complete. Automated results below were produced by the AI assistant in its own environment (headless Chromium, local server) on 2026-12-05. They are **not** yet the student's own test run and are **not** yet recorded in `tests.csv`. Manual testing with another person and checks on the deployed site have **not** been done yet.

## Automated checks

- **Tool:** Playwright (Python) with Chromium. Script: `tests/e2e_check.py`. Run: `python3 -m http.server 8765 --directory src` in one terminal, then `python3 tests/e2e_check.py` in another.
- **Scope:** 7 pages × 3 languages at 1280 px and 375 px; mobile menu; console errors; external requests; labels and alt text; `data-section` markers; translation key parity.

Results of the AI-run checks (2026-12-05, local server):

| Check | Before fixes | After fixes |
| --- | --- | --- |
| `<html lang>` changes to kk / ru / en on every page (21 cases) | pass | pass |
| Page `<title>` and meta description change with language | **fail on all 7 pages** | pass |
| Mobile menu opens on click, closes on Escape (375 px) | **fail** (links never shown) | pass |
| No horizontal page scrolling at 375 px (7 pages × 3 languages) | pass (the subjects table scrolls inside its own container) | pass |
| Form: empty submit shows three errors; invalid email shows an email error | pass | pass |
| Form: typing in Name clears the Name error | **fail** (cleared the Message error instead) | pass |
| Language choice persists to the next page | pass | pass |
| Console errors, requests to other domains, `http://` references | none | none |
| Every `<img>` has alt, every input has a label, `data-section` values present (contact page has `contact` and `privacy`) | pass | pass |
| Dictionaries kk / ru / en have identical key sets (123 keys each) | pass | pass |

Not verified by any run yet: that the `mailto:` link opens a real email client with the correct subject and body in each language (needs a manual test).

**To do (student):** run the script locally, take screenshots into `docs/evidence/`, and record each result with its date in `docs/tests.csv`. Repeat on the deployed HTTPS site.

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

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** not yet verified. The deployed site and every resource must load over HTTPS. The source contains no `http://` references and no external resources (checked by search and by network log on the local server). To be confirmed on the hosted URL.
- **Input validation:** the contact form uses `novalidate` with its own checks: name and message must be non-empty, email must match a basic pattern. On invalid input the error messages are shown, the first invalid field receives focus, and the code returns before building the `mailto:` link. The messages are translated. The visitor's input is only URL-encoded into the `mailto:` link and never written into the page as HTML.
- **Secrets:** a search of `src/` found no keys, tokens or passwords. The Git history must also be checked before the final tag (for example `git log -p | grep -iE "password|token|secret|api[_-]?key"`); not yet done. Hosting and FTP credentials must never be committed.
- **Authentication:** none. The site has no accounts, no backend and no stored visitor data (`has_auth` is false in `submission.json`).
- **Failure handling:** every `localStorage` access is wrapped in `try/catch`; the language then falls back to the URL parameter or English. The HTML contains the English text, so the page stays readable if JavaScript fails. These behaviours are confirmed by code reading; a run with storage blocked and with JavaScript disabled has not been done.
- **Backup:** the source is in a public GitHub repository and in a local clone, and the first generated version also exists in the Bolt.new project. The release will be tagged `v1.0`.
