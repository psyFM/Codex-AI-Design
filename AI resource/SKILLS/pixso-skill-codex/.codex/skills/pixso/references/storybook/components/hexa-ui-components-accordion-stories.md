# Accordion

id: `hexa-ui-components-accordion-stories`
Импорт в React: `import { Accordion } from '@kl/hexa-ui'`

Компонент Accordion используется для группировки связанного контента, который можно разворачивать и сворачивать. В тело аккордеона можно помещать любой контент (текст / форму и т. д.).

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `activeKey` | string \| number \| string[] \| number[] |  |  | Key of the active panel |
| `defaultActiveKey` | string \| number \| string[] \| number[] |  |  | Key of the initial active panel |
| `disabled` | boolean |  |  | Disabled state |
| `theme` | light / dark |  |  | Custom theme |
| `withBorder` | boolean | true |  | With border or not |
| `expandIconPosition` | left / right | right |  | Icon position |
| `className` | string |  |  | Custom class name |
| `accordion` | boolean |  |  | Set accordion to a special mode when only one panel can be opened |
| `children` | ReactNode |  |  | React children |
| `onChange` | ((key: string \| number \| (string \| number)[]) => void) |  |  | Handler function calling when accordion tab clicked |
| `destroyInactivePanel` | boolean |  |  | Destroy inactive panel content |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Accordion: `?path=/story/hexa-ui-components-accordion-stories--accordion`
- Title Size: `?path=/story/hexa-ui-components-accordion-stories--title-size`
- With Border: `?path=/story/hexa-ui-components-accordion-stories--with-border`
- Disabled: `?path=/story/hexa-ui-components-accordion-stories--disabled`
- Additional Text: `?path=/story/hexa-ui-components-accordion-stories--additional-text`
- Tag After: `?path=/story/hexa-ui-components-accordion-stories--tag-after`
- Element Before / After: `?path=/story/hexa-ui-components-accordion-stories--element-before-after`
- Actions: `?path=/story/hexa-ui-components-accordion-stories--actions`
- Single And Multiple Mode: `?path=/story/hexa-ui-components-accordion-stories--single-and-multiple-mode`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-accordion-stories--docs`
