# TimeInput

id: `hexa-ui-components-datetime-pickers-timeinput-stories`
Импорт в React: `import { TimeInput } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `format` | HH:mm / HH:mm:ss / HH:mm:ss.ms / h:mm aaa | HH:mm:ss |  |  |
| `placeholder` | string |  |  |  |
| `theme` | light / dark |  |  |  |
| `value` | string |  |  |  |
| `onBlur` | (FocusEventHandler<HTMLInputElement> & FocusEventHandler) |  |  |  |
| `onChange` | ((value: string, mask?: IMaskInputProps) => void) |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `validationStatus` | default / error / success |  |  | Validation status |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-datetime-pickers-timeinput-stories--basic`
- Variants: `?path=/story/hexa-ui-components-datetime-pickers-timeinput-stories--variants`
- Color Tokens: `?path=/story/hexa-ui-components-datetime-pickers-timeinput-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-timeinput-stories--docs`
