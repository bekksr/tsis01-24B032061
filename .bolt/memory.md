# Project memory

## Product intent & audience

- Multi-page personal portfolio for Bekarys (student, KBTU, Information Systems; ID 24B032061) — a static site assignment (TSIS #01).
- Audience: recruiters, peers, instructors. Public-facing; privacy-conscious by design.

## Brand personality & voice

- Honest, understated, professional. Present goals as goals, interests as interests, team work as team work — never inflate.
- No fabrication of dates, grades, awards, links, or unimplemented features — a standing content rule.

## Visual design & UX direction

- Modern minimal dark theme: bg `#0b1220`, surface `#121b2e`, text `#e6edf7`, secondary `#9fb0c9`, accent `#2dd4bf`, secondary accent `#60a5fa`.
- Clean typography, consistent spacing, subtle borders, project cards (Smart Campus, FoodDelivery, Jedel.Group), subtle animations gated by `prefers-reduced-motion`.
- "BK" CSS initials block replaces a photo (no profile image).
- Responsive from 375px, no horizontal scroll, collapsible mobile nav below ~820px, visible focus rings, keyboard-accessible, semantic HTML, labeled form controls.
- Avoid generic template-like layouts.

## Decisions, constraints & rationale

- Stack: plain HTML5/CSS3/vanilla JS only; no frameworks, CDNs, external assets, backend, or auth; everything under `src/`; relative paths for static HTTPS hosting.
- Seven pages: index, education, subjects, activities, projects, plans, contact (Contact & Privacy combined). Assets: `styles.css`, `translations.js`, `i18n.js`, `main.js`, `contact.js`.
- Trilingual (kk/ru/en) with `data-testid="lang-*"` switches; updates all text, `<html lang>`, title, meta description; persists language in localStorage.
- Required markers: `data-testid="menu"`, and `data-section` values intro/education/subjects/activities/projects/plans/contact/privacy.
- Contact form: name/email/message → validated `mailto:` handoff to bekksr06@gmail.com with URL-encoded subject/body; explicit messaging about what the site does not do (store/send/confirm delivery). GitHub link `https://github.com/bekksr` with `target="_blank" rel="noopener noreferrer"` on footer + contact page.
- Subjects page uses exactly the eight confirmed disciplines from the student's table (Programming Principles I/II, Algorithms & Data Structures, OOP, Databases, Web Development, Software Development Tools, IT Infrastructure & Computer Networks).
- Education: KBTU / Information Systems; previous school: 208 school of gymnasium. No invented academic details.
- No private repo links; only verified public links.
- Built and structurally verified (markers, internal links) in a prior turn; not yet visually verified in a browser or deployed to real hosting.

## Open questions & assumptions

- Final visual check (mobile menu, language switching) pending in preview; deployment untested.
- localStorage is used only for language preference; confirm this matches hosting environment expectations.
- No external fonts/images allowed — typography limited to system font stack; confirm this reads well once visually reviewed.