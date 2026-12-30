# Card

id: `hexa-ui-components-card`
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

- Playground: `?path=/story/hexa-ui-components-card--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-card--docs`
