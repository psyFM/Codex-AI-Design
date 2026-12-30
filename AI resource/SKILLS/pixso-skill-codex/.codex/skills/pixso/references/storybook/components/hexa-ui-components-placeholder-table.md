# P

id: `hexa-ui-components-placeholder-table`
Импорт в React: `import { P } from '@kl/hexa-ui'`

Используется для временного отображения пустого состояния или заглушки.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `type` | "MTR3" \| "MTR4" \| "BTM2" \| "BTM3" \| "BTM4" \| "BTM5" \| "BTR2" \| "BTR3" \| "BTR4" \| "BTR5" \| "BTS4" \| "H1" \| "… |  |  | Text Type |
| `theme` | light / dark |  |  | Custom theme |
| `themedColor` | "disabled" \| "high" \| "low" \| "info" \| "medium" \| "critical" \| "positive" \| "primary" \| "secondary" \| "seconda… |  |  | @deprecated Use 'color' prop instead |
| `htmlTag` | span / h1 / h2 / h3 / h4 / h5 / h6 / p |  |  |  |

## Примеры (stories)

- In Table: `?path=/story/hexa-ui-components-placeholder-table--in-table`
- Horizontal Scrolling: `?path=/story/hexa-ui-components-placeholder-table--horizontal-scrolling`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-placeholder-table--docs`
