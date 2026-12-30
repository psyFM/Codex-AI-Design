# Badge

id: `hexa-ui-components-badge-stories`
Импорт в React: `import { Badge } from '@kl/hexa-ui'`

Компонент Badge предназначен для компактного отображения дополнительной информации, выступая либо в роли счетчика (показывает количество элементов, например, уведомлений), либо текстовой метки.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `className` | string |  |  | Custom class name |
| `count` | number |  |  | Displayed number |
| `text` | string |  |  | Displayed text (instead of count) |
| `overflowCount` | number | 99 |  | Max count to show |
| `title` | string |  |  | @deprecated Text to show when hovering over the badge |
| `showZero` | boolean |  |  | Whether to show badge when count is zero |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `size` | medium / large | medium |  | Size |
| `mode` | "high" \| "low" \| "info" \| "medium" \| "accent" \| "new" \| "update" \| "resolved" \| "critical" \| "positive" \| "ne… | neutral |  | Color mode |

## Примеры (stories)

- Mode: `?path=/story/hexa-ui-components-badge-stories--mode`
- Size: `?path=/story/hexa-ui-components-badge-stories--size`
- With Text: `?path=/story/hexa-ui-components-badge-stories--with-text`
- With Tooltip: `?path=/story/hexa-ui-components-badge-stories--with-tooltip`
- With Overflow: `?path=/story/hexa-ui-components-badge-stories--with-overflow`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-badge-stories--docs`
