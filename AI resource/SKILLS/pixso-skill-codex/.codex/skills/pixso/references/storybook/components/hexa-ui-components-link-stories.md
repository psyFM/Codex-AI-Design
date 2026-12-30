# Link

id: `hexa-ui-components-link-stories`
Импорт в React: `import { Link } from '@kl/hexa-ui'`

Обозначает возможность перехода на другую страницу.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `text` | string |  |  | Link text |
| `decoration` | none / icon | none |  | With icon or not |
| `disabled` | boolean |  |  | Disabled state |
| `visited` | boolean |  |  | Link can be visited |
| `icon` | ReactNode | <LinkExternal /> |  | Icon |
| `iconPosition` | after / before | after |  | Icon Position |
| `name` | string |  |  | Name for anchor |
| `isTooltipVisible` | boolean |  |  | Controls tooltip visibility only for link with icon |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium / large / noSize |  |  | Link text size |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-link-stories--basic`
- With Icon: `?path=/story/hexa-ui-components-link-stories--with-icon`
- Is Tooltip Visible: `?path=/story/hexa-ui-components-link-stories--is-tooltip-visible`
- In Text: `?path=/story/hexa-ui-components-link-stories--in-text`
- Size: `?path=/story/hexa-ui-components-link-stories--size`
- Disabled: `?path=/story/hexa-ui-components-link-stories--disabled`
- Visited: `?path=/story/hexa-ui-components-link-stories--visited`
- Color Tokens: `?path=/story/hexa-ui-components-link-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-link-stories--docs`
