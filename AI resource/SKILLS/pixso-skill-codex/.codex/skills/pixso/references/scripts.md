# Скрипты набора

Когда читать: нужен скрипт набора, его назначение или путь. Скрипты запускаются как `python3 -I <путь>`.

Скрипты этого скилла:

| Скрипт | Назначение |
| --- | --- |
| `scripts/weekly.sh` | Еженедельно: Storybook, папка паттернов, локальная библиотека Hexa UI, возраст манифеста (ставится `scripts/install_weekly_sync.sh`) |
| `scripts/update_hexa_local.sh` | Обновить пакеты Hexa UI в `~/hexa-ui-local` до последней версии с проверкой сборкой |
| `scripts/sync_storybook.py` | Обновить офлайн-копию Storybook |
| `scripts/check_patterns.py` | Сравнить новые выгрузки паттернов из `patterns-inbox/` с эталоном |
| `scripts/check_links.py` | Проверить ссылки между файлами набора (после правки скиллов) |
| `scripts/run_evals.py` | Прогнать эталонные кейсы ([эвалы](../evals/README.md)) |
| `scripts/html_lint.py` | Автопроверка вёрстки HTML в браузере: ровность, компоненты Hexa, заводские значения, доступность, исходники ([HTML-прототип](html-prototype.md#проверка-перед-сдачей)) |
| `scripts/parity_html.py` | Снимок текстов и позиций HTML для сверки с Pixso ([идентичность](../../ngfw-mockups/references/parity.md#автосверка)) |
| `scripts/merge_skills.py` | Объединить набор с копией коллеги, версии Codex и Codex ([порядок](maintenance.md#объединение-с-коллегами)) |
| `scripts/install.sh` | Установка набора из архива (Codex и Codex): раскладка, резерв прежней версии, автор, зависимости, расписание, хук, проверка; `--check` — только проверить |
| `scripts/codex_port.py` | Перевод набора в вид Codex и обратно: общий код для `build.sh` и `merge_skills.py` |
| `scripts/watch_comments.py` | Слежение за кнопкой «Исправить» в HTML-прототипе: запускается через Monitor, нажатие шлёт комментарии дизайнера в чат |
| `scripts/feedback_hook.py`, `scripts/install_feedback_hook.sh` | Хук-напоминание записать замечание дизайнера в журнал (правило 25) |

Скрипты других скиллов:

| Скилл | Скрипты |
| --- | --- |
| `ngfw-plan` | `validate_plan.py` — проверка плана |
| `pixso-api` | `pixso_snapshot.js`, `parity_compare.py`, `state.py`, `lint.py`, `pixso_lint.js`, `pixso_validator.js`, `find_component.js`, `export_manifest.js`, `build_manifest.py`, `manifest_age.py`, `build_catalog.py`, `decode_export.py`, `contact_sheet.py` |

