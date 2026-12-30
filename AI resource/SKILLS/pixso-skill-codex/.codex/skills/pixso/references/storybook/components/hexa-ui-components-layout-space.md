# Space

id: `hexa-ui-components-layout-space`
Импорт в React: `import { Space } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `direction` | horizontal / vertical |  |  | Direction |
| `size` | number |  |  | @deprecated Use gap instead |
| `gap` | Gap \| [Gap, Gap] |  |  | Gap between elements closest - 2px, dependent - 4px, related - 8px, grouped - 16px, section - 24px, separated - 32px |
| `wrap` | wrap / inherit / -moz-initial / initial / revert / revert-layer / unset / nowrap / wrap-reverse | wrap |  | Flex wrap |
| `align` | AlignItems | center |  | Flex align |
| `justify` | JustifyContent |  |  | Justify content |
| `height` | string |  |  | Height |
| `width` | string |  |  | Width |
| `maxWidth` | none / medium / large | none |  | none - no width limit, medium - 872px, large - 1592px |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-layout-space--basic`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-layout-space--docs`
