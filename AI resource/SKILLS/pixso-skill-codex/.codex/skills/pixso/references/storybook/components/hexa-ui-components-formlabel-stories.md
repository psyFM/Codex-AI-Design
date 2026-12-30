# FormLabel

id: `hexa-ui-components-formlabel-stories`
Импорт в React: `import { FormLabel } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `required` | boolean |  |  | Is required |
| `disabled` | boolean |  |  | Is disabled |
| `readOnly` | boolean |  |  | Is readonly |
| `tagsAfter` | string[] |  |  | Tags after label |
| `tooltip` | ReactNode |  |  | Popover content |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  | Parent Node which the popover should be rendered to |
| `popoverPlacement` | left / right / top / bottom |  |  | Popover position relative to the info icon |
| `popoverWidth` | number |  |  | Custom width for popover |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | primary / secondary |  |  | Color mode |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-formlabel-stories--basic`
- Custom Popover Width: `?path=/story/hexa-ui-components-formlabel-stories--custom-popover-width`
- Tags Array: `?path=/story/hexa-ui-components-formlabel-stories--tags-array`
- Color Tokens: `?path=/story/hexa-ui-components-formlabel-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-formlabel-stories--docs`
