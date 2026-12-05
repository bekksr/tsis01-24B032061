---
id: 4
date: 2026-12-05
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5 (medium)
stage: debugging
---
## Prompt summary

The student uploaded the project exported from Bolt.new so that the assistant could run it in a real browser, find what does not work and fix it.

## Exact prompt

The message contained only an attached file, without text:

````text
project-bolt-github-jlugepj3.zip
````

## Complete response

````text
Я прогнал сайт из Bolt в реальном браузере (Chromium, 7 страниц × 3 языка, десктоп и 375 px). Bolt сам сказал, что в браузере сайт не открывал, и это подтвердилось: он сломан в нескольких местах. Исправленная версия в архиве tsis01-fixed-project.zip.

Дефекты в исходной версии:

Мобильное меню не открывалось вообще. JS ставил класс open на <nav>, а CSS ждал его на <ul>. Исправлено в CSS. Кнопки языка в мобильной шапке теперь стоят над меню.
Title и meta description не переводились. <html lang> и текст страниц менялись, но заголовок вкладки и описание оставались английскими на всех 7 страницах. Код искал ключи page.title и page.description, которых в словаре нет, хотя переводы по страницам там были. Это нарушает FR-03.
Форма: при вводе в поле «Имя» снималась ошибка с поля «Сообщение», а не с «Имени». Классическая ошибка замыкания в цикле.
Переключение языка не обновляло URL (?lang=), хотя в дизайне это заявлено.
Функция appendLangToLinks никогда не срабатывала на HTTPS. Она работала бы только при заблокированном хранилище.
Переводы: в RU у предмета «Алгоритмы» стояло «Computer Science», я заменил на «Информатика». В KK подпись «Деректер жүйелері студенты» заменил на «Ақпараттық жүйелер студенті», как в остальном сайте.

Что работает. Все 3×7 комбинаций языка переключают <html lang>. Маркеры data-testid и data-section на месте на всех страницах. Горизонтального скролла на 375 px нет, таблица предметов скроллится внутри своего контейнера. Консольных ошибок, внешних запросов и http:// нет, у картинок и полей есть alt и label. Словари kk/ru/en содержат по 123 одинаковых ключа. Кнопки 40×40 px.

Структура репо:

AGENTS.md лежал в docs/evidence/, перенёс в корень. Копию README оттуда удалил.
Убрал package-lock.json (npm-проекта нет) и папку .bolt/.
Файла docs/evidence/01_initial_prompt.md в архиве нет. Положи его туда сам и проставь реальную дату отправки.
Папку tests/ с e2e_check.py добавил сам. Если боишься отклонения от шаблона, перенеси скрипт в docs/evidence/.
В 03_design.md исправил порог меню на 820 px, как в коде.

Требует твоего решения:

Не доказано сквозным тестом: mailto: реально открывает почтовый клиент и тело письма корректно в kk/ru. Проверь вручную с настоящим клиентом.
Публичный email bekksr06@gmail.com будет виден всем в коде сайта. Это твоё решение.
В education.school.text написано, что в школе «began my interest in programming and technology». Ты этого мне не говорил. Подтверди или убери. То же про описание специальности («foundations of programming, databases, web technologies…»).
В submission.json стоит «Toktar Bekarys» и пустые site_url и vibe_project_url. Заполни после деплоя и со ссылкой на Bolt-проект.

Про тесты. Мои прогоны были в моей песочнице, в docs/tests.csv я их не записывал. Запусти tests/e2e_check.py сам (команда в шапке файла), сделай скриншоты и вноси реальные результаты. Для ручного теста нужен ещё один человек. Дефекты 1–6 можно записать как найденные и исправленные, но с твоей реальной датой и коммитами.

Дальше:

Распакуй архив поверх репо, проверь git status и git diff, закоммить по логическим частям: исправления, структура, документы.
Запиши ai/exchange-02.md (implementation, Bolt) и ai/exchange-01.md (planning, этот разговор). Нужны точные промпты и полные ответы.
Следующий этап: тесты и 04_testing.md, потом деплой на InfinityFree.
Tsis01 fixed project
ZIP
````

## Output used

- The fixed `src/` (menu CSS, `data-page` and per-page title/description keys, form error handler, `?lang=` in the URL, two translations): commit `8e2a043`.
- `AGENTS.md` moved to the repository root and `tests/e2e_check.py` added: commit `7505310`.
- `docs/03_design.md` changed to the 820 px menu breakpoint: commit `4c1921e`.

## Problems found

- D-01 to D-07 in `docs/04_testing.md` (mobile menu, untranslated titles and descriptions, wrong error cleared, missing `?lang=`, link fallback never used, two translations).
- The `mailto:` hand-off could not be proven by the assistant; it was tested manually later (T-17).
- The repository had diverged from the Bolt commits on GitHub, which made the merge harder (see `ai/exchange-05.md`).

## Changes made

- The fixed files were copied into the repository and committed in logical parts.
- The defects are recorded as D-01 to D-07 and as review findings R-01 to R-05 in `docs/05_ai_review.md`.

## Verification sources

- Chromium runs at 1280 px and 375 px across 7 pages × 3 languages (`tests/e2e_check.py`).
- Later automated runs with `tests/run_tests.py`, locally and on the deployed site (`docs/tests.csv`).
- Before/after comparison: `git diff ab10343 8e2a043 -- src/`.
