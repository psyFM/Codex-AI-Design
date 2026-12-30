# Установка набора скиллов pixso в Codex (ChatGPT)

Codex читает скиллы того же формата, что Claude Code (`SKILL.md` с описанием). Работает в Codex CLI и приложении Codex на компьютере.

Для обычного чата ChatGPT есть отдельный архив `pixso-skill-chatgpt.zip` (Skills → Create → Upload from your computer). В чате доступна только часть работы: план по ТЗ, проверка макета по скриншоту, тексты интерфейса. Читать и менять файлы Pixso и собирать HTML-прототип можно только в Codex.

## Самый простой способ

1. Распакуй `pixso-skill-codex.zip` двойным щелчком.
2. Открой папку `pixso-skill-codex` в Codex.
3. Напиши: «Установи набор». Codex прочитает `AGENTS.md` в этой папке, спросит имя и поставит набор сам.

## Что нужно

- Codex CLI или приложение Codex, вход под аккаунтом ChatGPT.
- Node.js 18+ и npm; Python 3 с Pillow и Playwright.
- Доступ к Pixso с правом редактирования файлов.

## Быстрая установка

```bash
mkdir -p ~/pixso-install && tar -xzf pixso-skill-codex.tar.gz -C ~/pixso-install
```

```bash
bash ~/pixso-install/install.sh
```

Установщик разложит скиллы в `~/.codex/skills` и библиотеку в `~/hexa-ui-local`, сделает ссылки в `~/.agents/skills`, если эта папка есть, уберёт прежнюю версию в резерв и вернёт из неё твои записи. Он спросит имя и фамилию, проверит зависимости и Pixso MCP в `~/.codex/config.toml`, предложит еженедельную проверку. Можно попросить Codex: «Установи набор pixso из архива <путь>» — он запустит установщик с флагами `--name "Имя Фамилия"` и `--schedule` или `--no-schedule`.

Проверить установку позже: `bash ~/.codex/skills/pixso/scripts/install.sh --check`.

## Вручную

1. Распакуй архив в домашнюю папку:
   ```bash
   tar -xzf pixso-skill-codex.tar.gz -C ~
   ```
   Появятся `~/.codex/skills/pixso`, `pixso-api`, `ngfw-plan`, `ngfw-mockups`, `hexa-ui` и `~/hexa-ui-local`. Нужны все пять: они ссылаются друг на друга.
2. Если твоя версия Codex ищет скиллы в `~/.agents/skills`, сделай ссылки:
   ```bash
   mkdir -p ~/.agents/skills && for s in pixso pixso-api ngfw-plan ngfw-mockups hexa-ui; do ln -s ~/.codex/skills/$s ~/.agents/skills/; done
   ```
3. Подключи Pixso MCP: добавь в `~/.codex/config.toml`
   ```toml
   [mcp_servers.pixso]
   url = "https://pixso.net/mcp"
   ```
   затем войди: `codex mcp login pixso` (откроется браузер с входом в Pixso).
4. Зависимости:
   ```bash
   python3 -m pip install pillow playwright
   ```
5. Еженедельная проверка Storybook (macOS):
   ```bash
   bash ~/.codex/skills/pixso/scripts/install_weekly_sync.sh
   ```
6. Представься: впиши имя и фамилию. Они попадут в поле «Автор» журнала замечаний, и при объединении наборов будет видно, чьё правило. Не впишешь — `$pixso` спросит имя при первом запуске.
   ```bash
   echo "Имя Фамилия" > ~/.codex/skills/pixso/local/author.txt
   ```
7. Перезапусти Codex. Вызывай явно: `$pixso` и задача. Остальные скиллы `pixso` откроет сам: в Codex нет инструмента Skill, поэтому вместо загрузки он читает их `SKILL.md`.

## Ограничения

- Пути и команды MCP проверены по документации Codex на ноябрь 2026 года не до конца: если шаг 2 или 3 не сработал, смотри актуальную документацию Codex (developers.openai.com/codex).
- Набор писался и проверялся в Claude Code. **В Codex не тестировался.** В Codex возможны отличия в поведении: правила те же, но названия инструментов Pixso могут показываться иначе.
