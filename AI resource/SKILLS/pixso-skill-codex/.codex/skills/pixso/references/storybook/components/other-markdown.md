# Markdown

id: `other-markdown`
Импорт в React: `import { Markdown } from '@kl/hexa-ui'`

Компонент для отображения маркдаун-разметки

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `value` | string |  | да |  |
| `withoutTextStyle` | boolean |  |  | Returns markdown data inside <span /> (no inner styles applied) |
| `themedColor` | "disabled" \| "primary" \| "secondary" \| "secondary2" \| "base-icon" \| "baseicon" \| "secondary-solid" \| "secondary2… |  |  |  |
| `purify` | boolean | false |  | Enable DOMPurify sanitize |
| `breaks` | boolean | false |  | Render soft line breaks (\n) as <br> |

## Примеры (stories)

- Basic: `?path=/story/other-markdown--basic`
- MD Table: `?path=/story/other-markdown--md-table`
- MD List: `?path=/story/other-markdown--md-list`
- MD Quote: `?path=/story/other-markdown--md-quote`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/other-markdown--docs`
