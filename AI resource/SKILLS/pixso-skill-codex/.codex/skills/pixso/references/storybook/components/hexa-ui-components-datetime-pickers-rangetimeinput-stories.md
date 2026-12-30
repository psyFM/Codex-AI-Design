# RangeTimeInput

id: `hexa-ui-components-datetime-pickers-rangetimeinput-stories`
Импорт в React: `import { RangeTimeInput } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `format` | HH:mm / HH:mm:ss / HH:mm:ss.ms / h:mm aaa | HH:mm:ss |  |  |
| `placeholder` | string |  |  |  |
| `theme` | light / dark |  |  |  |
| `valueStart` | string |  |  |  |
| `valueEnd` | string |  |  |  |
| `onChangeStart` | ((value: string, mask?: IMaskInputProps) => void) |  |  |  |
| `onChangeEnd` | ((value: string, mask?: IMaskInputProps) => void) |  |  |  |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `validationStatus` | default / error / success |  |  | Validation status |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-datetime-pickers-rangetimeinput-stories--basic`
- Variants: `?path=/story/hexa-ui-components-datetime-pickers-rangetimeinput-stories--variants`
- Time Input Composition: `?path=/story/hexa-ui-components-datetime-pickers-rangetimeinput-stories--time-input-composition`
- Color Tokens: `?path=/story/hexa-ui-components-datetime-pickers-rangetimeinput-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-rangetimeinput-stories--docs`
