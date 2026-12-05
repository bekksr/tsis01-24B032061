# Initial Prompt for Bolt.new — TSIS #01

**Project:** Bekarys — Personal Portfolio  
**Student ID:** 24B032061  
**Status:** READY FOR FINAL CONTENT CONFIRMATION

Build a complete, responsive, multi-page personal portfolio website.

## 1. Technology

- Plain HTML5, CSS3 and Vanilla JavaScript.
- No React, Vue, Angular, frameworks, backend, database or authentication.
- No external scripts, fonts, libraries, images or CDNs.
- All website files must be inside `src/`.
- The website must work on static HTTPS hosting.

## 2. Website structure

Create exactly these seven pages:

1. `index.html` — Home
2. `education.html` — Education
3. `subjects.html` — Subjects
4. `activities.html` — Activities & Achievements
5. `projects.html` — Projects
6. `plans.html` — Future Plans
7. `contact.html` — Contact & Privacy

Assets:

- `src/assets/css/styles.css`
- `src/assets/js/translations.js`
- `src/assets/js/i18n.js`
- `src/assets/js/main.js`
- `src/assets/js/contact.js`

Use relative paths so all pages work when uploaded to hosting.

## 3. Personal information

Public name: Bekarys

University: Kazakh-British Technical University (KBTU).

Major: Information Systems.

Previous school: 208 school of gymnasium.

Do not invent study dates, academic achievements, awards or qualifications.

Do not publish a profile photograph. Use a CSS-based BK initials element.

## 4. Languages

The website must fully support:

- Kazakh (`kk`)
- Russian (`ru`)
- English (`en`)

Translate all essential content, navigation, buttons, form labels, validation messages, privacy information, page titles and meta descriptions.

Every page must contain:

- `data-testid="lang-kk"`
- `data-testid="lang-ru"`
- `data-testid="lang-en"`

Switching languages must:
- Update all visible text.
- Update `<html lang>`.
- Update the page title and meta description.
- Preserve the current page.
- Persist the selected language safely.

Use correct Kazakh characters.

## 5. Navigation and required markers

Every page must have a consistent header and footer.

On mobile, provide a collapsible navigation menu with:

`data-testid="menu"`

Required section markers:

- Home: `data-section="intro"`
- Education: `data-section="education"`
- Subjects: `data-section="subjects"`
- Activities: `data-section="activities"`
- Projects: `data-section="projects"`
- Future Plans: `data-section="plans"`
- Contact: `data-section="contact"`
- Privacy: `data-section="privacy"`

## 6. Design

Follow the design specification in `docs/03_design.md`.

Visual direction:
- Modern minimal portfolio.
- Dark theme.
- Background: `#0b1220`
- Surface: `#121b2e`
- Main text: `#e6edf7`
- Secondary text: `#9fb0c9`
- Accent: `#2dd4bf`
- Secondary accent: `#60a5fa`

Use:
- Clean typography.
- Consistent spacing.
- Project cards.
- Subtle borders.
- Responsive layouts.
- Accessible contrast.
- Visible keyboard focus.
- Subtle animations respecting `prefers-reduced-motion`.

Do not use generic template-like layouts.

## 7. Education and subjects

Present KBTU and Information Systems accurately.

Previous school: 208 school of gymnasium.

For Subjects, do not invent completed coursework. Use only subjects confirmed by the student. If the final list is not supplied, leave the content clearly marked for student confirmation in the development output, not as visible placeholder text on the public website.

## 8. Activities

Interests:
- Programming
- Technology
- Gym
- Football

Present these as personal interests, not professional achievements.

Do not invent extracurricular activities or awards.

## 9. Projects

Create three project cards.

### Smart Campus
Individual student project. React, TypeScript and Vite.

Describe it as a Smart Campus room availability application. Do not claim features that have not been implemented.

### FoodDelivery
Team project.

Student contribution: AUTH + CORE.

Technologies: Django REST Framework and JWT authentication.

Clearly identify it as a team project.

### Jedel.Group
Team ERP and purchasing system project.

Student contribution: User Acceptance Testing and Security Requirement Audit.

Clearly identify it as a team project.

Do not publish private repository links. Only include verified public links.

## 10. Future Plans

Present future goals as goals, not achievements:

- Improve software development skills.
- Gain practical programming experience.
- Develop cybersecurity knowledge.
- Build useful real-world applications.

## 11. Contact form

Create a contact form with:

- Name
- Email
- Message

Recipient email:

`bekksr06@gmail.com`

Use a `mailto:` handoff with URL-encoded subject and message.

The form must validate inputs before opening the visitor's email application.

Clearly explain that:
- The website does not store messages.
- The website does not send messages itself.
- The visitor's email application must complete the sending process.
- The website cannot confirm delivery.

Provide a visible GitHub link:

https://github.com/bekksr

Use `target="_blank"` and `rel="noopener noreferrer"`.

## 12. Privacy

Explain in all three languages:

- The site displays only the information published on its pages.
- No accounts, analytics or tracking are used.
- The contact form opens the visitor's own email application.
- Messages are not stored by the website.
- The selected language may be stored in localStorage.
- No private phone number, home address, grades or documents are published.

Ensure these statements match the actual implementation.

## 13. Responsive design and accessibility

- Support screens from 375px width.
- No horizontal page scrolling.
- Semantic HTML.
- Keyboard-accessible navigation.
- Visible focus indicators.
- Labels for all form controls.
- Meaningful image alt attributes.
- Unique page titles.
- UTF-8 encoding.
- Viewport meta tag on every page.

## 14. Quality requirements

Before finishing:

1. Verify all seven pages.
2. Verify all three languages.
3. Verify all required `data-testid` markers.
4. Verify all eight `data-section` values.
5. Verify mobile navigation.
6. Verify contact form validation.
7. Verify all internal links.
8. Check that no insecure HTTP assets are used.
9. Check that no personal information beyond the approved content is exposed.
10. List every created file.

Do not fabricate test results, achievements, qualifications, project contributions or external links.

Do not claim that the website has been deployed or tested on real hosting unless that work has actually been completed.

Follow the supplied design and requirements documents instead of introducing a different design.