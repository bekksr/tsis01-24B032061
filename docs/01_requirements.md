# Requirements Baseline and Agile Plan

## Project overview

**Project name:** Bekarys — Personal Portfolio  
**Project type:** Multi-page personal portfolio website  
**Student ID:** 24B032061  
**Group:** Tue, 13 - 16  
**Vibe-coding platform:** Bolt.new  
**Target hosting:** InfinityFree (free subdomain, HTTPS)

The project is a public, multi-page portfolio that presents the student's education, selected coursework, interests, activities, projects, achievements and future plans. The website must provide complete Kazakh, Russian and English versions of its essential content and work on desktop and mobile devices.

## Target audience

1. **Recruiters and potential employers** who want to understand the student's background, interests and practical project experience.
2. **Developers and technology professionals** who want to review selected projects, technical interests and professional links.
3. **University staff and classmates** who want to learn about the student's education, coursework and extracurricular activities.
4. **General visitors** who want a concise overview of the student's profile and a way to make contact.

## User goals

- Understand who the student is and what the portfolio is about.
- Review the student's KBTU education, Information Systems major and previous school information that the student chooses to publish.
- Explore selected completed subjects and learning outcomes.
- Review hobbies, extracurricular activities and verifiable achievements.
- Open selected project descriptions and safe public project links.
- Understand the student's future study and career plans.
- Switch the interface between Kazakh, Russian and English without losing access to the current page.
- Send a message using the contact form workflow.
- Understand what information the website displays and whether it stores visitor data.

## Scope

### In scope

- A multi-page website with the following pages or equivalent routes:
  - **Home:** short introduction and navigation to the portfolio sections.
  - **Education:** KBTU, Information Systems and selected previous-school information.
  - **Subjects:** selected completed subjects and concise, accurate descriptions.
  - **Activities:** hobbies, extracurricular activities and achievements.
  - **Projects:** selected projects, the student's contribution and safe public links where available.
  - **Future Plans:** academic and professional interests and plans.
  - **Contact & Privacy:** contact form, professional links and a short privacy statement.
- Kazakh (`kk`), Russian (`ru`) and English (`en`) language support for all essential content, navigation, controls, validation feedback and page metadata.
- A language selector available on every main page. Changing language must update the document's `html` language attribute and keep the visitor on the corresponding page where practical.
- Responsive layouts for desktop and mobile, including a 375 CSS-pixel-wide viewport without horizontal page scrolling.
- Semantic HTML, keyboard-accessible controls, visible focus styles, meaningful page titles, UTF-8 metadata and alternative text for informative images. Main content blocks must expose the required `data-section` markers: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact` and `privacy`.
- A contact form with name, email and message fields, client-side validation and a clearly disclosed `mailto:` handoff. Submitting the form opens the visitor's configured email application with a prefilled message; it does not send or store the message on a project server.
- Public source code in the required GitHub repository and deployment to a free InfinityFree subdomain over HTTPS.
- Documentation, diagrams, AI-use records, testing evidence and deployment evidence required by the TSIS #01 submission guide.

### Out of scope

- User accounts, authentication, roles or an administration dashboard.
- A custom backend, database or server-side storage of contact messages.
- Online payments, e-commerce or booking functionality.
- Analytics, advertising trackers or collection of visitor personal data.
- Publishing private documents, grades, home address, personal phone number or information about another person without permission.
- Claiming skills, achievements, work experience or project contributions that cannot be verified.

## Constraints

- The repository must be public and named `tsis01-24B032061`.
- The required repository structure and case-sensitive file names from the submission guide must be preserved.
- The website must be hosted on InfinityFree using a free subdomain; no paid hosting or domain purchase is planned.
- The deployed website and all resources used by it must be available over HTTPS. No insecure `http://` assets should be included.
- The required languages are Kazakh, Russian and English. Essential information must not remain untranslated in any of these versions.
- The project is developed individually. AI-generated output must be reviewed, understood and verified by the student.
- The implementation should use a static frontend suitable for the selected hosting environment. No backend service is assumed.
- The contact form uses a `mailto:` workflow. Its success depends on the visitor having an email application or handler configured; the website cannot confirm message delivery.
- Only content the student is comfortable publishing may be included. Public project links and reused assets must be checked before publication.

## Risks and mitigations

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| RK-01 | AI-generated text contains inaccurate personal or academic claims | Misleading public profile | Verify every factual statement and remove unsupported claims before publication. |
| RK-02 | One or more language versions are incomplete or inconsistent | Reduced usability and failed language checks | Maintain parallel translations and review every page in KK, RU and EN. |
| RK-03 | Layout overflows or controls are difficult to use on mobile | Poor mobile experience | Test at 375 CSS pixels and correct overflow, spacing and navigation issues. |
| RK-04 | Contact form is mistaken for a server-backed messaging service | Visitor expectations are not met | Explain that submission opens the visitor's email application and that the site does not store or confirm delivery. |
| RK-05 | Reused images, icons or components have unclear licensing | Copyright or attribution issue | Prefer original assets or assets with clear reuse terms and record each source and license in `LICENSES.md`. |
| RK-06 | Public repository or website exposes private information or credentials | Privacy or security incident | Review content and commit history; exclude secrets, private identifiers and sensitive documents. |
| RK-07 | Hosting configuration or HTTPS is unavailable or behaves differently after upload | Website cannot be accessed reliably | Verify the deployed HTTPS URL, assets, navigation and language switching after deployment; document hosting limitations. |
| RK-08 | External links or images become unavailable | Broken content | Check essential links and assets before release and remove or replace broken resources. |

## Exclusions and privacy boundaries

The website is a public portfolio, not a personal-data archive. The student will decide which biographical details are appropriate to disclose. Private identifiers, home address, personal phone number, grades, identity documents, private photographs and confidential information must be omitted. Information or photographs involving another person may be published only with appropriate permission. Contact details should use professional public links or the disclosed contact-form workflow rather than exposing unnecessary personal data.

## Functional and non-functional requirements

The complete, traceable requirement list is maintained in [`requirements.csv`](requirements.csv). It contains at least 8 functional requirements, 6 non-functional requirements, 6 user stories and Given/When/Then acceptance criteria for every user story.

### Functional requirement summary

- **FR-01:** Provide the required multi-page portfolio navigation and page content.
- **FR-02:** Provide a language selector on every main page.
- **FR-03:** Display complete essential content in Kazakh, Russian and English.
- **FR-04:** Preserve the current page when the visitor changes language, where practical.
- **FR-05:** Provide a validated contact form using the disclosed `mailto:` workflow.
- **FR-06:** Provide a privacy statement explaining the site's data-handling limits.
- **FR-07:** Provide accessible navigation, meaningful page metadata and the required `data-section` markers for the main content blocks.
- **FR-08:** Provide safe project and professional links with clear labels.

### Non-functional requirement summary

- **NFR-01:** Responsive design, including a 375 CSS-pixel viewport without horizontal scrolling.
- **NFR-02:** Accessibility through semantic structure, keyboard operation, labels, focus visibility and image alternative text.
- **NFR-03:** Privacy by data minimisation and no server-side storage of visitor messages or personal data.
- **NFR-04:** Secure delivery through HTTPS and no committed secrets or insecure external assets.
- **NFR-05:** Usability through consistent navigation, clear feedback and understandable language controls.
- **NFR-06:** Maintainability through reusable page components, centralised translations and organised source files.
- **NFR-07:** Performance through appropriately sized assets and avoidance of unnecessary dependencies.

## User stories and acceptance criteria

The CSV contains six user stories, each linked to one or more functional requirements and followed by a stable acceptance-criterion ID. Each acceptance criterion must be covered by at least one test in `tests.csv` before final submission.

## Prioritised backlog and iterations

Priorities use `high`, `medium` and `low`. Iteration numbers are planning assignments, not claims that work has already been completed.

### Iteration 1 — Baseline and working portfolio structure

1. Confirm the public/private content inventory and approved biography details.
2. Implement the multi-page structure and navigation (FR-01).
3. Implement the language selector and translation structure (FR-02, FR-03, FR-04).
4. Add the initial content to Home, Education, Subjects, Activities, Projects and Future Plans.
5. Add the initial Contact & Privacy page and explain the planned `mailto:` behaviour (FR-05, FR-06).
6. Create sitemap, desktop/mobile wireframes and UML diagrams.

**Iteration 1 exit criteria:** all required pages exist; navigation works; language switching is available on every main page; essential content is present in all three languages; the initial design and architecture are documented.

### Iteration 2 — Quality, validation and release readiness

1. Complete and review all translations and page metadata (FR-03, FR-07).
2. Complete contact-form validation and the `mailto:` handoff (FR-05).
3. Review privacy wording and remove any unnecessary personal information (FR-06, NFR-03).
4. Verify project and professional links (FR-08).
5. Improve responsive behaviour, accessibility, performance and maintainability (NFR-01, NFR-02, NFR-05, NFR-06, NFR-07).
6. Execute automated and manual tests, including testing with at least one other person.
7. Deploy to InfinityFree, verify HTTPS and repeat essential checks on the deployed site.
8. Prepare evidence, reports, presentation and the final tagged release.

**Iteration 2 exit criteria:** the deployed website passes the recorded acceptance tests; no known critical broken links or missing assets remain; three languages and mobile layout are verified; documentation and submission artifacts are complete.

## Change control and supervision checkpoints

Requirements may change after a teacher checkpoint or a verified test finding. Any change must be recorded in the relevant checkpoint/documentation file, reflected in `requirements.csv`, and linked to affected tests. Do not mark a requirement or test as complete until it has been implemented and verified. Checkpoint entries must describe actual meetings, feedback and decisions; do not invent supervision events.
