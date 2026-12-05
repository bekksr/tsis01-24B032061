# Design

**Project:** Bekarys — Personal Portfolio
**Student ID:** 24B032061
**Task:** T3 — Software design and UML
**Status:** Draft v1. The design is a proposal. It has not been reviewed at Checkpoint #02 yet (see `08_checkpoints.md`). Nothing described here is implemented or tested until the later tasks record it.

## Sitemap and wireframes

### Sitemap

Source: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd)

The site has seven static pages. Every page has the same header (brand, navigation, language buttons) and footer.

| # | Page | File in `src/` | `data-section` | Purpose |
|---|---|---|---|---|
| 1 | Home | `index.html` | `intro` | Short introduction, links to the other pages |
| 2 | Education | `education.html` | `education` | KBTU, Information Systems major, previous school |
| 3 | Subjects | `subjects.html` | `subjects` | Selected subjects actually studied |
| 4 | Activities & Achievements | `activities.html` | `activities` | Hobbies, extracurricular activities, verified achievements |
| 5 | Projects | `projects.html` | `projects` | Smart Campus, FoodDelivery, Jedel.Group with the real contribution and safe public links |
| 6 | Future Plans | `plans.html` | `plans` | Study and career goals, written as goals |
| 7 | Contact & Privacy | `contact.html` | `contact` and `privacy` | Contact form, GitHub link, privacy statement |

### Wireframes

Low-fidelity wireframes are editable SVG text files. They show layout only, not final colours or text.

- Desktop (about 1280 px): [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg) — Home, Projects, Contact & Privacy.
- Mobile (375 px): [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg) — Home, menu open, Projects, Contact & Privacy.

Layout decisions shown in the wireframes:

- No profile photo. The Home page uses an initials block ("BK"), as decided in the content inventory.
- On desktop, the navigation links are in a row and the language buttons are on the right.
- On mobile, the navigation links collapse into a menu opened by a button with `data-testid="menu"`.
- The language buttons are never inside the collapsed menu. They stay in the header on every screen size, so they are always one tap away.
- Project cards stack in one column on mobile. Cards never use fixed widths wider than the viewport.

### Visual style

| Token | Value | Use | Contrast on `#0b1220` (background) | Contrast on `#121b2e` (cards) |
|---|---|---|---|---|
| `--bg` | `#0b1220` | Page background | — | — |
| `--surface` | `#121b2e` | Cards, header | — | — |
| `--text` | `#e6edf7` | Body text | 15.89 : 1 | 14.58 : 1 |
| `--muted` | `#9fb0c9` | Secondary text | 8.49 : 1 | 7.80 : 1 |
| `--accent` | `#2dd4bf` (teal) | Links, buttons, focus ring | 10.06 : 1 | 9.23 : 1 |
| `--accent-2` | `#60a5fa` (blue) | Secondary accents | 7.36 : 1 | 6.76 : 1 |

The ratios were calculated with the WCAG 2.x relative-luminance formula. All of them are above the 4.5 : 1 minimum for normal text. Dark text (`--bg`) on a teal button has a ratio of 10.06 : 1.

Typography uses a system font stack (`system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`). It renders Kazakh-specific letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) without loading a font from another site.

## UML diagrams

All sources are Mermaid text files in `docs/diagrams/`. They can be edited and rendered with Mermaid (for example `mmdc -i file.mmd -o file.svg`).

| Diagram | Source | Shows |
|---|---|---|
| Use-case diagram | [`use-case.mmd`](diagrams/use-case.mmd) | What a visitor can do: navigate, switch language, read content, review projects, fill in the form (with validation and `mailto:` handoff), read privacy |
| Sequence diagram | [`sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd) | Page load and language change: URL → saved value → dictionary → DOM, `<html lang>`, title, meta |
| Component diagram | [`component.mmd`](diagrams/component.mmd) | Pages, shared blocks, JavaScript modules, CSS, hosting |
| Sitemap | [`sitemap.mmd`](diagrams/sitemap.mmd) | Page structure and external links |

Mermaid has no native UML use-case notation. `use-case.mmd` uses a flowchart with an actor, system boundary and `include` / `extend` labels to express the same model.

## Architecture and page structure

The site is a **static multi-page website** written in plain HTML, CSS and JavaScript. It has no backend, database, authentication or build step. The files in `src/` are uploaded unchanged to the InfinityFree `htdocs` folder.

Planned layout of `src/` (final names are confirmed after the Bolt.new prototype is reviewed):

```text
src/
├── index.html
├── education.html
├── subjects.html
├── activities.html
├── projects.html
├── plans.html
├── contact.html
└── assets/
    ├── css/styles.css
    ├── js/
    │   ├── translations.js   KK / RU / EN dictionary (all text)
    │   ├── i18n.js           language logic
    │   ├── main.js           menu toggle, initialisation
    │   └── contact.js        form validation and mailto handoff
    └── img/                  original SVG/CSS graphics only
```

Every page contains:

- `<meta charset="utf-8">`, a viewport meta tag and a unique `<title>`.
- A skip link, a `<header>` with `<nav>`, a `<main>` with the `data-section` blocks, and a `<footer>`.
- Language buttons with `data-testid="lang-kk"`, `lang-ru` and `lang-en`, and a menu button with `data-testid="menu"`.
- Alt text on every informative image. Decorative graphics use `alt=""` or `aria-hidden="true"`.

Traceability from design elements to requirements:

| Design element | Requirements |
|---|---|
| Seven pages, shared header and footer | FR-01, US-01 / AC-01 |
| Language buttons on every page, `lang-*` test ids | FR-02, FR-03, FR-04, US-02 / AC-02 |
| `data-section` blocks, semantic structure, titles, UTF-8 | FR-07, NFR-02 |
| Project cards with labelled links | FR-08, US-03 / AC-03 |
| Contact form, validation, `mailto:` handoff | FR-05, US-04 / AC-04, US-05 / AC-05 |
| Privacy statement | FR-06, NFR-03 |
| Responsive CSS, mobile menu | NFR-01, US-06 / AC-06 |
| Keyboard focus styles, labels | NFR-02, US-06 / AC-06 |
| `translations.js`, reusable pages | NFR-06 |
| No external scripts, system fonts, original graphics | NFR-04, NFR-07 |

## Navigation

- The primary navigation lists all seven pages on every page. The current page is marked with `aria-current="page"`.
- Desktop: links are shown in a row.
- Mobile (below about 768 px): the links collapse into a menu. The menu button has `data-testid="menu"`, `aria-expanded` and `aria-controls`. It opens and closes by mouse, touch and keyboard (Enter, Space, Escape closes).
- Internal links are relative (`education.html`), so the site works from any path on the host. External links (GitHub) use HTTPS, open with `rel="noopener noreferrer"` and have a descriptive label.
- Language is kept when moving between pages (see below).

## Language switching

Mechanism: **client-side dictionary**.

1. `translations.js` holds one object with the keys `kk`, `ru` and `en`. Each has the same set of string keys for navigation, page content, buttons, form labels, validation messages, privacy text, page titles and meta descriptions.
2. Elements that contain text have `data-i18n="key"`. Attributes such as `placeholder`, `aria-label` and `content` use `data-i18n-attr`.
3. On page load, `i18n.js` chooses the language in this order: the `?lang=` URL parameter, then the saved value in `localStorage`, then `en`. A value other than `kk`, `ru` or `en` is ignored.
4. `setLanguage(code)` fills all `data-i18n` elements, updates `document.title` and the meta description, sets `<html lang="kk|ru|en">`, sets `aria-pressed` on the active language button, saves the choice and updates the URL with `history.replaceState`. The visitor stays on the same page.
5. Internal links get `?lang=` added by script when storage is not available, so the choice also survives navigation without storage.
6. A very small inline script in `<head>` sets `<html lang>` from the saved value before the page is painted. This avoids a visible flash and keeps the attribute correct for tools that read it early.
7. The English text is also written in the HTML. If JavaScript fails, a visitor still sees readable English content.

Terminology rule: one agreed term per concept (for example "Projects / Жобалар / Проекты") is used on all pages. Translations are reviewed by the student; machine translation may assist but is never published unchecked.

## Storage

- No server-side storage. There is no backend, database or contact-message storage.
- Browser storage: one `localStorage` key holding only the language code (`kk`, `ru` or `en`). It is not personal data and is never sent anywhere. Reads and writes are wrapped in `try/catch`, and the site works if storage is blocked.
- No cookies, no analytics, no third-party scripts, fonts or form services.
- Contact form: submitting valid input builds a `mailto:` link with the recipient, subject and body. The visitor's email application opens. The site cannot confirm delivery and says so on the page.
- The privacy statement (all three languages) must describe exactly this behaviour, including the language-preference value.

## Design decisions and trade-offs

### D-01 — One set of pages with a client-side dictionary, instead of separate pages per language

| | |
|---|---|
| **Chosen** | One HTML file per page. Text is filled from `translations.js` according to the selected language. |
| **Alternative** | Three copies of every page (`/kk/`, `/ru/`, `/en/`). |
| **Reasons** | The translations stay in one place (NFR-06). A change in layout is made once, not three times. The language button can switch the language without leaving the page (FR-04). The automated check looks for `<html lang>` change after a click, which this mechanism does directly. |
| **Costs** | Content depends on JavaScript. Search engines see less of the Kazakh and Russian text. The English text is duplicated in the HTML as a fallback, so it must be kept in sync with the dictionary. |
| **Mitigation** | English fallback in the HTML. A manual check of every page in all three languages (T5/T6). |

### D-02 — Static multi-page site in plain HTML, CSS and JavaScript, instead of a single-page app or a framework

| | |
|---|---|
| **Chosen** | Seven static pages, shared CSS and a few small scripts. No build tools. |
| **Alternative** | A single-page application (React or similar) with client-side routing. |
| **Reasons** | The task requires a multi-page site and free InfinityFree hosting where files are uploaded as they are. There is nothing to compile, so the repository, the `src/` folder and the hosted copy are the same files. Fewer dependencies mean fewer security and licensing questions (NFR-04, NFR-07) and the code is small enough for the student to explain line by line. Each page has its own URL and title. |
| **Costs** | The header, navigation and footer markup is repeated in seven files. Adding a page means editing every file's navigation. |
| **Mitigation** | Keep the repeated block identical and short; check it with a search across `src/*.html` before release. |

### D-03 — Language buttons always visible in the header, outside the mobile menu

| | |
|---|---|
| **Chosen** | KK / RU / EN buttons stay in the header on every screen size. Only the page links go into the mobile menu. |
| **Alternative** | Put the language buttons inside the collapsed menu to save space. |
| **Reasons** | A visitor can change language with one tap, which supports usability (NFR-05) and "without becoming lost". The buttons are reachable without first opening the menu, which makes the three-language check simple and reliable. |
| **Costs** | The header is tighter at 375 px. The brand, three small buttons and the menu button must fit in one row. |
| **Mitigation** | Short labels (KK, RU, EN), minimum touch target of 40 × 40 px, and a test at 375 px. |

### D-04 — Dark-only theme

| | |
|---|---|
| **Chosen** | One dark theme with the contrast values listed above. |
| **Alternative** | Light and dark themes following `prefers-color-scheme`. |
| **Reasons** | One theme is less CSS to maintain and test (NFR-06). Every colour pair was checked against WCAG contrast. |
| **Costs** | Visitors who prefer a light theme or print the page get no alternative. |
| **Mitigation** | Add print-friendly CSS if time allows. Document it as a known limitation if it is not done. |

## Reused components

No third-party component is planned.

- No CSS framework, JavaScript library, icon set or web font.
- No photo. The "BK" initials block and any decorative shapes are written in CSS or inline SVG by the author.
- The first version of the code will be generated by Bolt.new (T4). Generated code is not an external licensed component, but it is AI-assisted output. It will be recorded in `ai/exchange-NN.md`, reviewed, and cleaned of unused files, packages and placeholder text.

If any component is added later, it must be listed in `LICENSES.md` with its source, owner and licence, and this section must be updated.

## Open points for Checkpoint #02

- Confirm the public display name ("Bekarys") and the spelling of the previous school.
- Confirm that the teacher accepts Mermaid-based use-case notation and SVG wireframes.
- Record the real feedback and decisions in `08_checkpoints.md`. Do not record an approval that did not happen.
