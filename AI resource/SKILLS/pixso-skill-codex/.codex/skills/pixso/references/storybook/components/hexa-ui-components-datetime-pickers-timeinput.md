# TimeInput

id: `hexa-ui-components-datetime-pickers-timeinput`
Импорт в React: `import { TimeInput } from '@kl/hexa-ui'`

TimeInput — поле ввода времени с маской на базе Textbox.Masked TimeInput применяют в формах и фильтрах, когда пользователю нужно указать одно значение времени без привязки к дате: время начала события, длительность, точку в расписании. Маска ввода снижает ошибки формата и ускоряет заполнение по сравнению с обычным текстовым полем. Для интервала времени «с — по» используйте RangeTimeInput . Для…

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

- Playground: `?path=/story/hexa-ui-components-datetime-pickers-timeinput--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-timeinput--docs`
