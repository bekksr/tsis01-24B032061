# AI workflow and agentic review

## Context given to the agent

- **Tool:** Claude (claude.ai chat). Model: _[fill in the model name shown in the chat interface]_. Review date: 2026-12-05.
- **Documents provided:** requirements baseline and Agile plan, content inventory and privacy assessment, `requirements.csv`, the project roadmap, the TSIS #01 submission guide and course slides, and the course template archive.
- **Repository:** `https://github.com/bekksr/tsis01-24B032061` (public). The repository page could be read; the `docs/` folder could not be read by the agent, so the student's own documents were provided as text.
- **Design inputs:** `docs/03_design.md`, the Mermaid diagrams and the SVG wireframes, produced earlier in the same conversation.
- **Code reviewed:** the Bolt.new-generated `src/` folder (7 HTML pages, `styles.css`, `translations.js`, `i18n.js`, `main.js`, `contact.js`), supplied as a ZIP archive.
- **Constraints given:** requirements FR-01 to FR-08 and NFR-01 to NFR-07, the `data-testid` and `data-section` markers, HTTPS only, no secrets or private data in the repository, no invented tests, results or approvals.
- **Review scope requested:** requirements coverage, security and privacy, accessibility, maintainability. The agent ran the site in headless Chromium on a local server and read the source. The student re-verifies every finding before recording a decision.

## Review findings

Decisions R-01 to R-05 are recorded from actions the student has already taken. Decisions R-06 to R-11 are **open**: the student must verify each finding in the code and record a real decision (accepted, corrected or rejected) with a reason. The guide requires at least 3 accepted, 1 corrected and 1 rejected in the final table.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Mobile menu never opens: JS adds `open` to `<nav id="site-nav">`, CSS expects it on `.nav-links`. Change the CSS selector to `#site-nav.open .nav-links`. | accepted | Reproduced in Chromium at 375 px: `aria-expanded` became true but the links stayed hidden. After the fix the menu opens and Escape closes it. | commit 8e2a043, `src/assets/css/styles.css`, `tests/e2e_check.py` |
| R-02 | Page `<title>` and meta description do not change with the language: `i18n.js` reads `page.title` and `page.description`, which do not exist in the dictionary. Add `data-page` to `<html>` and read `<page>.title` / `<page>.description`. | accepted | Reproduced on all 7 pages: `html lang` and body text changed, title and description stayed English (violates FR-03). Per-page keys already existed in all three languages. | commit 8e2a043, `src/*.html`, `src/assets/js/i18n.js`, `tests/e2e_check.py` |
| R-03 | Form error clearing bug: the `input` handler uses a loop variable that always points to the last field, so typing in Name clears the Message error. Replace the loop with `Object.keys(fields).forEach`. | accepted | Reproduced: after empty submit, typing in Name removed the Message error and left the Name error visible. After the fix the Name error clears. | commit 8e2a043, `src/assets/js/contact.js` |
| R-04 | Move `AGENTS.md` to the repository root and remove files not needed by a static site (`package-lock.json`, `.bolt/`). | accepted | The submission guide requires `AGENTS.md` at the root. The site has no npm dependencies. | commit 7505310 (`AGENTS.md`); removal of `package-lock.json` and `.bolt/` in the post-merge cleanup commit |
| R-05 | Menu breakpoint differs between design (768 px) and code (820 px); make them consistent. | corrected | The agent offered two options: change the code to 768 px, or record the difference in the design document. The mismatch was real, but the first option was not applied; the working 820 px layout was kept and the design document was corrected instead. | commit 4c1921e, `docs/03_design.md` |
| R-06 | Heading levels skip from `h1` to `h3` on Education, Activities, Projects and Future Plans. Use `h2` for section headings. | _open_ | _Verify in the HTML and decide._ | `src/education.html`, `src/activities.html`, `src/projects.html`, `src/plans.html` |
| R-07 | `input:focus, textarea:focus` sets `outline: none`; the focus indicator on form fields is only a border colour change. Keep a visible outline with `:focus-visible`. | _open_ | _Check in a browser with the keyboard (Tab) and decide._ | `src/assets/css/styles.css` (rule near line 294) |
| R-08 | Some `aria-label` values are fixed English strings (menu button, main navigation, language group), so screen-reader labels stay English in KK and RU. Translate them through `data-i18n-attr`. | _open_ | _Verify with DevTools in KK and RU and decide._ | `src/*.html`, `src/assets/js/translations.js` (`nav.menu` key exists but is unused) |
| R-09 | The recipient email address is written in `contact.js`, so scrapers can read it. Consider whether to publish this address at all, or use only the GitHub link. | _open_ | _Privacy decision belongs to the student._ | `src/assets/js/contact.js` |
| R-10 | Add a Content-Security-Policy `<meta>` tag to limit script sources. | _open_ | _Consider the inline script in `<head>` and any code the free host injects; test on the deployed site before deciding._ | `src/*.html` |
| R-11 | The header, navigation and footer markup is repeated in 7 HTML files; a change must be made seven times. | _open_ | _This is a known trade-off of decision D-02 in `docs/03_design.md`; decide whether to keep it._ | `docs/03_design.md`, `src/*.html` |
