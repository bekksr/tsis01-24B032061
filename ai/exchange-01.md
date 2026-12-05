---
id: 1
date: 2026-12-05
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5 (medium)
stage: planning
---
## Prompt summary

The student shared the course template, the submission guide, the lesson slides and their own T1 and T2 documents, gave the repository link and asked the assistant to continue with the next part of the plan: the T3 design.

## Exact prompt

The message consisted of six attachments (three pasted-text files, `tsis01-template 1.zip` and two PDF files) and the text below. The contents of the attachments are not reproduced here; T1 and T2 are in `docs/01_requirements.md` and `docs/02_content_privacy.md`.

````text
я короче уже создал репозиторий вот ссылка на нее: https://github.com/bekksr/tsis01-24B032061 и на первые два T2 уже сделал анализ t1: , t2: , t3 теперь нужно дальше доделать части вот план
````

## Complete response

````text
Сначала проверю репозиторий и шаблон, чтобы работать с тем, что реально лежит в репо.

Репозиторий публичный, структура шаблона на месте (ai/, docs/, src/, submission/ и корневые файлы). Содержимое docs/ GitHub мне не отдал, поэтому заполнены ли у тебя 01_requirements.md и 02_content_privacy.md, я не вижу. Проверь это командой git status и на странице репозитория.

Что сделано по T3 Design:

03_design.md заполнен по всем заголовкам шаблона: карта сайта, каркасы, UML, архитектура, навигация, переключение языка, хранение данных, решения с компромиссами, переиспользуемые компоненты и таблица связи с FR/NFR.
Диаграммы Mermaid проверены компилятором и рендерятся: sitemap.mmd, use-case.mmd, sequence-language-switch.mmd, component.mmd. В Mermaid нет нативной нотации use-case, поэтому use-case.mmd сделан как flowchart с актором и include/extend. В design-документе это отмечено.
Каркасы для десктопа (1280 px) и мобильного (375 px) в виде редактируемых SVG. Я отрендерил их и поправил наложения.
Палитра: контрасты посчитаны по WCAG, все пары выше 4.5:1 (основной текст 15.89:1, бирюзовый акцент 10.06:1).
Четыре решения с компромиссами:
словарь переводов на JS вместо отдельных страниц на каждом языке;
статические HTML-страницы вместо SPA;
кнопки языка всегда в шапке, а не в мобильном меню;
только тёмная тема.

Куда положить файлы. Скопируй папку docs/ из скачанных файлов в репозиторий и закоммить:

bash
cd ~/путь/к/tsis01-24B032061
git pull
git status
git add docs/03_design.md docs/diagrams/
git commit -m "T3: design document, UML diagrams, wireframes"
git push

Чекпоинт #02. Одобрение преподавателя я не записывал. В docs/08_checkpoints.md в раздел «02 Design» вставь только то, что реально произошло: дату, что показал, какой был фидбек и решения. Если встречи ещё не было, пиши прямо «Checkpoint #02 not yet held».

Два замечания по плану:

Нумерация в твоём плане (T3–T8) не совпадает с нумерацией файлов в гайде. По гайду 04_testing.md относится к T6, 05_ai_review.md к T7, 06_deployment.md к T8. Называй файлы строго как в гайде.
Этот разговор можно записать как реальный AI exchange (planning/design), но только по-настоящему: дата, инструмент Claude, точный промпт и полный ответ. Дорабатывать его после факта нельзя.

Перед кодом проверь два пункта из твоего pre-publication checklist: публичное имя («Bekarys») и написание школы. Если всё ок, следующий шаг T4: соберу тебе детальный промпт для Bolt.new на основе этого дизайна и требований, и сохраним его в docs/evidence/.

Файлы:

03_design.md
sitemap.mmd
use-case.mmd
sequence-language-switch.mmd
component.mmd
wireframe-desktop.svg
wireframe-mobile.svg
03 design
Документ
·MD
Sitemap
Диаграмма
·MMD
Use case
Диаграмма
·MMD
Sequence language switch
Диаграмма
·MMD
Component
Диаграмма
·MMD
Wireframe desktop
Изображение
·SVG
Wireframe mobile
Изображение
·SVG
````

## Output used

- `docs/03_design.md` (sitemap, wireframes, architecture, navigation, language switching, data storage, design decisions D-01 to D-04, reusable components, traceability to FR/NFR).
- `docs/diagrams/sitemap.mmd`, `use-case.mmd`, `sequence-language-switch.mmd`, `component.mmd`, `wireframe-desktop.svg`, `wireframe-mobile.svg`.
- Committed in `74db973` ("T3: design document, UML diagrams, wireframes").

## Problems found

- The assistant could not read the `docs/` folder on GitHub, so it could not confirm the state of T1 and T2.
- Mermaid has no native use-case notation; the use-case diagram is a flowchart with an actor and include/extend labels.
- The menu breakpoint in the design (768 px) later turned out to differ from the generated code (820 px); see R-05 in `docs/05_ai_review.md`.

## Changes made

- The student added the files to the repository as given.
- Later the design document was corrected to the 820 px breakpoint used in the code (commit `4c1921e`).

## Verification sources

- The rendered diagrams and SVG wireframes in `docs/diagrams/`.
- Contrast ratios in `docs/03_design.md` (WCAG 4.5:1 threshold).
- Submission guide: required diagrams and at least 2 design decisions with trade-offs.
