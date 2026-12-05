---
id: 3
date: 2026-12-05
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5 (medium)
stage: testing
---
## Prompt summary

After placing the draft testing and review documents in the repository, the student asked what to do next. The assistant built an automated test runner that records results in `docs/tests.csv`.

## Exact prompt

````text
я их поставил что делаем дальше
````

## Complete response

````text
Сначала сверюсь с гайдом и твоим requirements.csv, чтобы следующий шаг был точным, а не по памяти.

Дальше tests.csv. Сделал для него скрипт run_tests.py. Он прогоняет 16 автотестов в браузере, сам делает скриншоты в docs/evidence/ и записывает строки в docs/tests.csv. Все шесть AC покрыты. Проверял скрипт в своей песочнице, там он выдал 15 PASS. T-14 (HTTPS) нельзя проверить локально, он ждёт твой адрес. Эти результаты я в репо не клал, в tests.csv должны попасть только результаты твоего запуска.

При проверке скрипт нашёл ещё один реальный дефект (D-09). При первом заходе i18n.js принимал пустое хранилище за заблокированное и переписывал все ссылки в абсолютные (/index.html?lang=en). В подпапке хостинга такие ссылки сломались бы. Я переписал эту логику, патч лежит в i18n.js в карточке выше.

1. Обнови файлы и установи Playwright. Файлы из карточек положи в src/assets/js/i18n.js и tests/run_tests.py.

bash
cd ~/путь/к/tsis01-24B032061
echo ".venv/" >> .gitignore
python3 -m venv .venv
source .venv/bin/activate
pip install playwright
python -m playwright install chromium

Папку .venv ни в коем случае не коммить.

2. Запусти тесты на локальном сервере. В первом окне Terminal:

bash
python3 -m http.server 8765 --directory src

Во втором окне:

bash
cd ~/путь/к/tsis01-24B032061
source .venv/bin/activate
python tests/run_tests.py --base http://localhost:8765/

Скрипт создаст docs/tests.csv (20 строк) и скриншоты docs/evidence/t01.png и далее. Строки T-17…T-20 ручные: скрипт кладёт в них только шаблон. При повторном запуске заполненные ручные строки сохраняются.

3. Добавь дефект в docs/04_testing.md в таблицу Defects, строкой после D-07:

| D-09 | On first visit i18n.js rewrote all internal links to absolute paths (/index.html?lang=en) because empty storage was treated as blocked storage | tests/run_tests.py (T-01, T-16 crashed) | fixed | src/assets/js/i18n.js |

Номер D-08 оставь как есть. В блоке Automated checks допиши строкой, что результаты теперь пишет tests/run_tests.py в docs/tests.csv, а e2e_check.py остаётся как быстрая проверка.

4. Закоммить:

bash
git add .gitignore src/assets/js/i18n.js tests/run_tests.py docs/tests.csv docs/evidence docs/04_testing.md
git commit -m "Fix link rewriting on first visit, add test runner and local test results"
git push

Что делать дальше, по порядку. Сейчас субботний вечер, до дедлайна около 26 часов.

Сегодня: шаги выше, потом деплой на InfinityFree по инструкции из моего прошлого ответа.
На живом сайте: повтори запуск с --base https://твой-сайт/. Тогда заработает T-14, а tests.csv будет описывать задеплоенную версию, как и требует чеклист «tested after upload». Затем пройди ручные T-17…T-20. Для T-19 нужен другой человек (друг с телефоном). Его замечания запиши в таблицу «Manual user testing» в 04_testing.md.
Завтра утром:
решения по R-06…R-11 (скажи, какие находки принимаешь, и я внесу правки в код);
ai/exchange-01…06;
06_deployment.md, 07_reflection.md, 08_checkpoints.md;
файлы в submission/, тег v1.0 и форма.

Пришли вывод run_tests.py после запуска. Если что-то упадёт, разберём вместе. Если всё зелёное, скажи, и идём деплоить.

Run tests
Код
·PY
i18n
Код
·JS
````

## Output used

- `tests/run_tests.py`: 16 automated browser tests (T-01 to T-16) and 4 manual templates (T-17 to T-20); writes `docs/tests.csv` and screenshots to `docs/evidence/` (commit `3c4db42`).
- The corrected `src/assets/js/i18n.js` for defect D-09 (commit `83cfbef`).
- `.venv/` added to `.gitignore` (commit `62d4c7b`).

## Problems found

- D-09: on a first visit `i18n.js` treated empty storage as blocked storage and rewrote the internal links.
- The assistant's own sandbox results were not committed; only runs made later in the repository were recorded.
- Later, when run against the deployed site, the screenshots were taken before CSS transitions had finished; the runner was changed to wait 0.8 s (commit `494f532`).
- On the deployed site T-16 fails because the host requires JavaScript (D-10).

## Changes made

- The runner and the `i18n.js` fix were added to the repository as given.
- The suite was run locally and against `https://24b032061.freedev.app/`; results are in `docs/tests.csv` and `docs/04_testing.md`.

## Verification sources

- Local run on 2026-12-05: 15 PASS, 0 FAIL, T-14 not applicable.
- Run on the deployed site on 2026-12-05: T-01 to T-15 PASS, T-16 FAIL (D-10).
- `docs/requirements.csv`: every AC-01 to AC-06 is covered by at least one test.
