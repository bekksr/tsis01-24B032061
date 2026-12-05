# Content Inventory and Privacy / Ethical Risk Assessment

**Project:** Bekarys — Personal Portfolio  
**Student ID:** 24B032061  
**Group:** Tue, 13 - 16  
**Version:** 1.1  
**Status:** Working draft — personal facts and publication permissions must be checked before launch.

## 1. Content inventory

| Page / section | Content to publish | KK / RU / EN | Source / owner | Publication notes |
|---|---|---|---|---|
| Home / Introduction | Short introduction, study area, interests and navigation | Required in all three languages | Student-authored | Use only confirmed facts; do not invent awards or experience |
| Education | Current university and Information Systems study; previous school: **208 school of gymnasium** | Required in all three languages | Student; school name supplied by student | Confirm exact official school name and preferred spelling before launch |
| Subjects | Relevant courses and areas of study | Required in all three languages | Student / study records | Add only subjects actually studied; do not imply mastery from course attendance |
| Activities & Achievements | Hobbies: **programming, technology, gym, football**; verified extracurricular activities and achievements | Required in all three languages | Student-authored; certificates only if owned and approved | Hobbies may be described as interests, not formal achievements |
| Projects | **Smart Campus, FoodDelivery, Jedel.Group** | Required in all three languages | Student project work and repository evidence | Describe personal contribution accurately; distinguish individual work from team work; link only to public repositories/pages that are safe to share |
| Future Plans | Learning and career goals | Required in all three languages | Student-authored | Present as goals, not completed outcomes |
| Contact | Contact form and GitHub professional link | Required in all three languages | Student-owned GitHub profile; form behavior depends on implementation | No phone number or home address; explain clearly whether the form opens an email app or uses a real service |
| Privacy | Short privacy notice | Required in all three languages | Student-authored | Must match actual data collection and form implementation |
| Profile image | No profile photo | N/A | Not applicable | Do not add a personal photo; use initials or a neutral visual treatment if needed |
| Icons / illustrations / fonts | Interface assets, if any | N/A | Record each source in `LICENSES.md` | Prefer original CSS/HTML or assets with clear reuse terms |

## 2. Personal information classification

| Information | Classification | Decision |
|---|---|---|
| Display name | Public, after confirmation | Publish the preferred public name only after checking its spelling |
| Student ID | Private / coursework-only | Keep in repository documentation if required; do not display on the public portfolio |
| University and major | Public, after verification | May be shown as education information |
| Previous school — 208 school of gymnasium | Public only with student approval | Use the supplied name; confirm official spelling before launch |
| Hobbies — programming, technology, gym, football | Public | Present as interests |
| Project names — Smart Campus, FoodDelivery, Jedel.Group | Public only where project/repository access permits | Explain actual role and contribution; do not expose private team data |
| GitHub profile | Public professional link | Link to the student's own public GitHub profile |
| Phone number, home address, personal documents | Private | Do not publish |
| Passwords, tokens, API keys, private repository URLs | Confidential | Never place in website, screenshots, or Git history |
| Grades, certificates, other people's photos/details | Private unless separately approved | Omit unless there is a clear reason and permission |

## 3. Contact form and privacy behavior

The website is planned as a static portfolio without a custom backend, database, or user authentication.

- The form must not claim that messages are securely stored or successfully delivered unless a real service is implemented and tested.
- If the form uses `mailto:`, state that it opens the visitor's email application and that the website itself does not store submissions.
- Collect only the minimum necessary fields, such as name, email address, and message.
- Do not add analytics, tracking, or third-party form services without documenting them and updating this notice.
- The GitHub profile is the professional contact link.
- If the implementation changes, update the privacy notice to describe the actual behavior.

## 4. Ethical and security risk assessment

| Risk | Possible impact | Mitigation |
|---|---|---|
| Oversharing personal information | Unwanted contact or privacy exposure | Publish only necessary education and interest information; omit phone and address |
| Incorrect or exaggerated claims | Misleading portfolio content | Verify education, achievements, skills, and project contributions |
| Copyright / licensing issue | Takedown or academic integrity concern | Use original assets or assets with clear licenses; document sources in `LICENSES.md` |
| AI-generated inaccuracies or bias | False or inappropriate statements | Review all generated text; retain only facts confirmed by the student |
| Contact form misunderstanding | Visitors may believe messages are stored or delivered when they are not | Explain the actual form behavior and test it |
| Repository or hosting account compromise | Website defacement or exposure of secrets | Use strong unique passwords and MFA where available; never commit secrets |
| Third-party dependency risk | Broken or unsafe external scripts/assets | Minimize dependencies and document any external resources |
| Unapproved information about others | Privacy or consent violation | Do not publish other people's personal data or photos without permission |

## 5. Pre-publication checklist

- [ ] Confirm the exact public display name.
- [ ] Confirm the official spelling of “208 school of gymnasium”.
- [ ] Add only subjects actually studied.
- [ ] Write accurate descriptions of Smart Campus, FoodDelivery, and Jedel.Group, including the student's own contribution.
- [ ] Confirm each project link is public and safe to share.
- [ ] Use no profile photo.
- [ ] Add the student's GitHub profile link.
- [ ] Complete `LICENSES.md` for every reused asset.
- [ ] Test the contact form and make the privacy notice match its real behavior.
- [ ] Review KK, RU, and EN versions for meaning and accuracy.

**Evidence note:** This document records content planning and risk decisions. It is not evidence that the website, contact form, translations, or security controls have already been implemented or tested.
