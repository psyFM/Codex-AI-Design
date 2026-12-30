# Локальная библиотека Hexa UI

Назначение: собирать HTML-прототипы на Hexa UI без сети и без Storybook.

- `packages/` — архивы пакетов последних проверенных версий (обновляются еженедельно).
- `template/` — готовый проект (Vite, React 17, TypeScript) с установленными зависимостями.
- `new-prototype.sh <папка>` — новый прототип копией шаблона, без сети.

Справка по свойствам компонентов без Storybook: файлы `*.d.ts` в `template/node_modules/@kaspersky/hexa-ui/src/<компонент>/`.

Обновление (нужна сеть): в `packages/` выполнить `npm pack @kaspersky/hexa-ui@<версия> @kaspersky/hexa-ui-icons@<версия>`, в `template/` — `npm install <путь к архивам>`, затем `npm run build`.

Внутренний пакет `@kl/hexa-ui` в публичном npm отсутствует (404). Чтобы использовать его, скачай архив из сети компании в `packages/` и установи в `template/`.
