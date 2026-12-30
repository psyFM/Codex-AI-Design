# Card

id: `hexa-ui-components-card-stories`
Импорт в React: `import { Card } from '@kl/hexa-ui'`

Карточка помогает организовать информацию, выделить её на фоне остального контента, и показать на какие элементы интерфейса распространяются возможности настройки или редактирования.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | selected / base / filled |  |  | Color mode |
| `size` | small / medium / large |  |  | Size |
| `title` | CardTitleProps |  |  | Card title |
| `actions` | CardAction[] |  |  | Actions |
| `draggable` | boolean |  |  | If draggable |
| `closable` | boolean |  |  | If closable |
| `interactive` | boolean |  |  | If interactive |
| `onCloseButtonClick` | (() => void) |  |  | Handler for clicking close icon |
| `children` | ReactNode |  |  | Content of the card |
| `style` | CSSProperties |  |  | Inline styles |
| `maxHeight` | string |  |  | Max height. Scrollable when maxHeight provided, size !== 'small', and content overflows |
| `className` | string |  |  | Custom class name |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-card-stories--basic`
- Draggable: `?path=/story/hexa-ui-components-card-stories--draggable`
- Interactive: `?path=/story/hexa-ui-components-card-stories--interactive`
- With Title: `?path=/story/hexa-ui-components-card-stories--with-title`
- With Long Title: `?path=/story/hexa-ui-components-card-stories--with-long-title`
- With Actions: `?path=/story/hexa-ui-components-card-stories--with-actions`
- With Title And Actions: `?path=/story/hexa-ui-components-card-stories--with-title-and-actions`
- With Long Title And Actions: `?path=/story/hexa-ui-components-card-stories--with-long-title-and-actions`
- Mode: `?path=/story/hexa-ui-components-card-stories--mode`
- Size: `?path=/story/hexa-ui-components-card-stories--size`
- Cards Inside Card: `?path=/story/hexa-ui-components-card-stories--cards-inside-card`
- Scrollable: `?path=/story/hexa-ui-components-card-stories--scrollable`
- Color Tokens: `?path=/story/hexa-ui-components-card-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-card-stories--docs`
