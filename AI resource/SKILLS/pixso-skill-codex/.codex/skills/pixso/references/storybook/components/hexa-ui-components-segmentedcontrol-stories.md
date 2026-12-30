# SegmentedControl

id: `hexa-ui-components-segmentedcontrol-stories`
Импорт в React: `import { SegmentedControl } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `tabsData` | SegmentedControlItemProps[] |  | да | Tabs Data |
| `contentData` | Record<string, (properties: SegmentedContentProperties \| undefined) => ReactNode> |  | да | Content Data |
| `className` | string |  |  | Custom class name |
| `defaultActiveTab` | string |  |  | Initial segmented control item name |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium / large |  |  | Size |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-segmentedcontrol-stories--basic`
- Icons: `?path=/story/hexa-ui-components-segmentedcontrol-stories--icons`
- With Indicator: `?path=/story/hexa-ui-components-segmentedcontrol-stories--with-indicator`
- With Counter: `?path=/story/hexa-ui-components-segmentedcontrol-stories--with-counter`
- With Tooltip: `?path=/story/hexa-ui-components-segmentedcontrol-stories--with-tooltip`
- Color Tokens: `?path=/story/hexa-ui-components-segmentedcontrol-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-segmentedcontrol-stories--docs`
