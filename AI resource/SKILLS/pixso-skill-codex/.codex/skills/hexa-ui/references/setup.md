# Подключение Hexa UI (проверено 2026-10-09)

Источник: официальная документация `docs/01-GetStarted.mdx` + Storybook-декоратор `.storybook/decorators/withThemeProvider.tsx` из KasperskyLab/uif, проверено на тестовом приложении.

## Версии

| Пакет | Версия | Почему |
|---|---|---|
| `@kaspersky/hexa-ui` | 6.430.1 (последняя на npm на 2026-10-09) | В репозитории уже есть более новые версии (6.436.x), на npm они появляются с задержкой. Проверить: `npm view @kaspersky/hexa-ui version`. |
| `@kaspersky/hexa-ui-icons` | 2.26.1 | peer-зависимость ДС |
| `react`, `react-dom` | **17.0.2** | ДС разрабатывается на 17.0.2. На 18 ругаются `react-sortable-hoc` (Table → выбор колонок) и `react-zoom-pan-pinch` (Gallery). На 17 ругается только `slate-react` (RichTextEditor), но он проверен и работает. |
| `@types/react` / `@types/react-dom` | 17.0.83 / 17.0.25 | под React 17 |

Предупреждения `npm ls` о peer-зависимостях — ожидаемы, это не ошибка.

## Точка входа (React 17 → `ReactDOM.render`, не `createRoot`)

```tsx
import ReactDOM from 'react-dom'
import '@kaspersky/hexa-ui/design-system/global-style/styles.css'
import App from './App'

ReactDOM.render(<App />, document.getElementById('root'))
```

## Корень приложения

```tsx
import { ConfigProvider } from '@kaspersky/hexa-ui/design-system/context'
import { GlobalStyle } from '@kaspersky/hexa-ui/design-system/global-style'
import { themeColors } from '@kaspersky/hexa-ui/design-system/tokens'
import { ThemeKey } from '@kaspersky/hexa-ui/design-system/types'

const [theme, setTheme] = useState<ThemeKey>(ThemeKey.Light)

useEffect(() => {
  document.body.classList.toggle('theme-dark', theme === ThemeKey.Dark)
}, [theme])

<ConfigProvider theme={theme} locale='en-us'>
  <GlobalStyle />
  <div style={{ minHeight: '100vh', background: themeColors.bg.base[theme] }}>
    …экраны…
  </div>
</ConfigProvider>
```

Зачем каждая часть:
- `ConfigProvider` = `ThemeProvider` + `LocalizationProvider` (тема + переводы). Без него компоненты без стилей или падают.
- `GlobalStyle` **внутри** провайдера — так в официальном Storybook. Он создаёт CSS-переменные токенов и подгружает шрифты/типографику.
- Класс `theme-dark` на `body` — CSS-переменные тёмной темы объявлены под `.theme-dark`. Без него часть элементов остаётся светлой. Библиотека сама делает так же в `withTheme`.
- Фон страницы `themeColors.bg.base[theme]` — ДС **не красит body**. Без этого в тёмной теме фон белый, а светлый текст невидим (проверено).

## Локализация

`locale`: `'en-us'` или `'ru-ru'` (тип `LangType` из `@kaspersky/hexa-ui/helpers/localization/types`). Встроенные тексты компонентов (пагинация «Total 2» и т.п.) переводятся автоматически. Текст компонента расходится с библиотекой Pixso и дизайнер выбрал вариант Pixso — переопределяй ключ через `i18next.addResource` (см. `gotchas.md`, «Тексты компонентов»).
