---
id: 6
date: 2026-12-05
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5 (medium)
stage: review
---
## Prompt summary

The student noticed that the assistant had moved on to deployment while `docs/04_testing.md` and `docs/05_ai_review.md` were still empty, and asked to fill them first. The assistant ran an agentic review of the generated code (requirements, security and privacy, accessibility, maintainability) and recorded the findings R-01 to R-11.

## Exact prompt

In the chat the message ends with a "Показать еще" (show more) button, which is not part of the text.

````text
не переходя в t6 у меня осталось 04_testing.md пустым там щас: 

# Testing, security and quality

## Automated checks

## Manual user testing

## Defects and corrections

## HTTPS, input validation, secrets, authentication, failure handling, backup

 и 05_ai_review.md 

# AI workflow and agentic review

## Context given to the agent

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 |  |  |  |  |

а получается ты тут уже делаешь как я понял 06
````

## Complete response

````text
Ты прав, это моя ошибка с порядком. По гайду 04_testing.md (T6) и 05_ai_review.md (T7) идут до 06_deployment.md (T8), а я перескочил к деплою. Исправляю: заполню оба файла тем, что уже реально произошло, и честно пометю то, чего ещё не было. Для 05 сначала проведу настоящий review кода.

Да, я пошёл по плану деплоя, не закрыв сначала 04_testing.md и 05_ai_review.md. По гайду это задачи T6 и T7, а деплой — T8. Сейчас оба файла заполнены, всё, что ещё не происходило, помечено честно.

04_testing.md

Автоматические проверки. Скрипт tests/e2e_check.py и таблица результатов «до и после исправлений». Сказано прямо, что их прогнал я в своей среде, а не ты.
Дефекты. D-01…D-07 с коммитом 8e2a043. D-08 открыт и ссылается на R-06…R-08.
Раздел про HTTPS, валидацию, секреты и бэкап. Заполнено то, что подтверждено кодом. Остальное явно помечено: HTTPS на живом сайте, проверка истории Git на секреты, запуск с заблокированным storage и без JavaScript.
Ручное тестирование. Раздел с пустой таблицей, потому что оно ещё не проводилось.

05_ai_review.md

Контекст агента. Описан по факту этого чата. Поле с названием модели ты заполни сам по интерфейсу.
R-01…R-04: accepted. Это меню, title/meta, обработчик формы и перенос AGENTS.md. Все с коммитами. Для R-04 удаление package-lock.json и .bolt/ будет в cleanup-коммите после слияния.
R-05: corrected. Расхождение 768 против 820 px: код оставили, поправили документ (коммит 4c1921e).
R-06…R-11: открыты. Это новые находки моего review этого же кода:
заголовки перескакивают с h1 на h3;
у полей формы фокус обозначен только цветом рамки;
aria-label кнопки меню, навигации и переключателя языка остаются английскими в KK и RU;
email зашит в contact.js;
предложение добавить CSP;
шапка дублируется в 7 файлах.

Для каждой открытой находки сначала сам проверь её в коде или DevTools и впиши настоящее решение. По гайду в итоговой таблице нужен минимум один rejected. Я намеренно не проставил rejected за тебя: это должно быть твоё решение. Например, CSP может сломаться из-за скриптов, которые подмешивает бесплатный хостинг, а email можно оставить, если ты осознанно хочешь, чтобы его видели. Если какую-то находку принимаешь, скажи, и я внесу правку в src/.

Что осталось сделать тебе:

Запустить tests/e2e_check.py у себя и записать результаты с датой в tests.csv. Там нужно минимум 12 тестов, каждый AC с 01 по 06 должен быть покрыт, плюс скриншоты в docs/evidence/.
Провести ручной тест с одним человеком и заполнить таблицу в 04_testing.md.
Принять решения по R-06…R-11 и заменить _open_.
Проверить историю Git на секреты командой из 04_testing.md.

Положи файлы в docs/ и закоммить:

bash
git add docs/04_testing.md docs/05_ai_review.md
git commit -m "docs: add testing report and agentic review (draft)"
git push

Теперь можно продолжить деплой (T8). После него в 04_testing.md добавишь результаты проверок на живом сайте и HTTPS. Чем двигаемся дальше: правим выбранные находки из R-06…R-11 или идёшь деплоить?

04 testing
Документ
·MD
05 ai review
Документ
·MD
````

## Output used

- `docs/04_testing.md` and `docs/05_ai_review.md` drafts (commit `d3f04a2`): defects D-01 to D-08 and review findings R-01 to R-11.

## Problems found

- The assistant had changed the order of the tasks (deployment before testing and review); the student noticed it.
- Six findings (R-06 to R-11) were left open for the student to verify instead of being decided by the assistant.

## Changes made

- Each open finding was re-checked in the code and in Chromium in the Claude Code session, then decided by the student:
  - R-06 accepted (commit `9154add`);
  - R-07 accepted (commit `97896c4`);
  - R-08 accepted (commit `7a03b98`);
  - R-09 rejected;
  - R-10 rejected;
  - R-11 rejected.
- Final table: 7 accepted, 1 corrected, 3 rejected (`docs/05_ai_review.md`).

## Verification sources

- Code and browser evidence recorded for each finding in `docs/05_ai_review.md`.
- Automated tests after the fixes: T-11 (focus), T-12 (labels) and the full suite, locally and on the deployed site (`docs/tests.csv`).
- Screenshots before and after R-06 compared byte for byte at 1280 px and 375 px.
