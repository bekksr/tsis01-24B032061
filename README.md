# TSIS #01 personal website

## Student

- Name: Bekarys
- Student ID: 24B032061
- Group: Tue, 13 - 16

## Links

- Repository: https://github.com/bekksr/tsis01-24B032061
- Website: https://24b032061.freedev.app/ (InfinityFree, HTTPS)
- Vibe-coding platform: Bolt.new — https://bekksr-tsis01-24b032-rdbt.bolt.host

## Scope

A static multi-page personal portfolio in Kazakh, Russian and English: education, subjects, activities, projects, future plans, and a contact form with a disclosed `mailto:` handoff. No backend, accounts or tracking. Details: `docs/01_requirements.md`, `docs/03_design.md`.

## How to run

```bash
python3 -m http.server 8000 --directory src
# open http://localhost:8000
```

Or open `src/index.html` directly in a browser.

## Repository map

- `src/` — website files, uploaded to InfinityFree `htdocs`
- `docs/` — requirements, content and privacy, design, testing, AI review, deployment, reflection, checkpoints, `requirements.csv`, `tests.csv`
- `docs/diagrams/` — Mermaid sources and SVG wireframes
- `docs/evidence/` — initial prompt, first output, screenshots
- `ai/` — AI exchange records
- `submission/` — final files for submission

> This repository is public. Never commit passwords, tokens, test logins or private data. Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
