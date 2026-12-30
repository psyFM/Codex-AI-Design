# RangeTimeInput

id: `hexa-ui-components-datetime-pickers-rangetimeinput`
Импорт в React: `import { RangeTimeInput } from '@kl/hexa-ui'`

RangeTimeInput — поле выбора интервала времени «с — по» с маской ввода RangeTimeInput применяют в формах и фильтрах, когда пользователю нужно указать интервал времени без привязки к дате: рабочие часы, временное окно, диапазон в расписании. Единый контрол с двумя полями и общим разделителем удобнее двух отдельных TimeInput . Для интервала дат с календарём используйте RangePicker . Для одного…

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

- Playground: `?path=/story/hexa-ui-components-datetime-pickers-rangetimeinput--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-rangetimeinput--docs`
