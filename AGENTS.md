# Agent instructions

## Scope

Bekarys — Personal Portfolio: a public, static, multi-page personal website for Software Engineering TSIS #01 (student ID 24B032061).

- Pages: Home, Education, Subjects, Activities & Achievements, Projects, Future Plans, Contact & Privacy.
- Languages: Kazakh (`kk`), Russian (`ru`), English (`en`) for all essential content, navigation, buttons, validation messages and page metadata.
- Plain HTML, CSS and JavaScript. No backend, database, authentication, analytics, third-party scripts, web fonts or frameworks.
- Contact form uses a disclosed `mailto:` handoff. The site does not store or confirm messages.
- Out of scope: accounts, payments, tracking, private data (phone, address, grades, documents, photos).
- Design sources: `docs/03_design.md` and `docs/diagrams/`. Requirements: `docs/requirements.csv`.

## Commands

- Run locally: open `src/index.html` in a browser, or from the repo root run `python3 -m http.server 8000 --directory src` and open `http://localhost:8000`.
- Run tests: `python3 -m venv .venv && .venv/bin/pip install playwright`, then `.venv/bin/python tests/run_tests.py --base http://localhost:8000/` (writes `docs/tests.csv` and `docs/evidence/tNN.png`).
- Check for insecure assets: `grep -rn "http://" src/` (must return nothing).
- Check for secrets before every commit: `git diff --staged` and review.
- Deploy: upload the contents of `src/` to InfinityFree `htdocs` (File Manager or FTP). Use the HTTPS URL.

## Conventions

- Files live in `src/`; names are lowercase. Text content only in `src/assets/js/translations.js` (plus the English fallback in HTML).
- Every page has `<meta charset="utf-8">`, a viewport tag, a unique `<title>` and `<html lang>`.
- Required markers: `data-testid="lang-kk"`, `lang-ru`, `lang-en`, `menu`; `data-section` values `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- Every `<img>` has `alt`. No horizontal scrolling at 375 px.
- Semantic HTML, visible focus styles, labels on form fields.
- All text files are UTF-8. Meaningful commit messages, one logical change per commit.
- Never invent achievements, skills, tests, AI exchanges or teacher approvals. Mark unknown facts as unknown and ask the student.
- Check the current Git status before making changes, and the Git diff after.

## Acceptance criteria

- AC-01 to AC-06 in `docs/requirements.csv` pass, each covered by a test in `docs/tests.csv`.
- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
