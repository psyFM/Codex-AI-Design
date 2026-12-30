# SegmentedControl

id: `hexa-ui-components-segmentedcontrol`
Импорт в React: `import { SegmentedControl } from '@kl/hexa-ui'`

SegmentedControl — набор вкладок для переключения между связанными представлениями SegmentedControl применяют для переключения между небольшим числом связанных представлений в одном контексте: например, для предфильтров или разных представлений одной формы. Все варианты должны быть доступны одновременно и иметь короткие, различимые подписи. Для навигации между независимыми разделами приложения…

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

- Playground: `?path=/story/hexa-ui-components-segmentedcontrol--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-segmentedcontrol--docs`
