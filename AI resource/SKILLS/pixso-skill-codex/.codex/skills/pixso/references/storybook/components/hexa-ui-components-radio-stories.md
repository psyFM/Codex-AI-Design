# Radio

id: `hexa-ui-components-radio-stories`
Импорт в React: `import { Radio } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `vertical` | boolean |  |  | If orientation is vertical |
| `disabled` | boolean |  |  | Is disabled |
| `readonly` | boolean |  |  | Is readonly |
| `invalid` | boolean |  |  | Is invalid |
| `role` | string |  |  | HTML role |
| `options` | RadioOption[] |  | да | Array of options |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  | Popup container for tooltips |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-radio-stories--basic`
- Inline Options: `?path=/story/hexa-ui-components-radio-stories--inline-options`
- With Description: `?path=/story/hexa-ui-components-radio-stories--with-description`
- With Tooltip: `?path=/story/hexa-ui-components-radio-stories--with-tooltip`
- With Dependent Element: `?path=/story/hexa-ui-components-radio-stories--with-dependent-element`
- Required: `?path=/story/hexa-ui-components-radio-stories--required`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-radio-stories--docs`
