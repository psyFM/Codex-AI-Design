# RangePicker

id: `hexa-ui-components-datetime-pickers-rangepicker-stories`
Импорт в React: `import { RangePicker } from '@kl/hexa-ui'`

Интерактивный компонент выбора даты. В качестве основы используется стилизованный компонент `DatePicker` из `antd`, который, в свою очередь, построен на `rc-picker`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `disabled` | ((boolean \| [boolean, boolean]) & boolean) |  |  | Is disabled |
| `value` | ([EventValue<Date>, EventValue<Date>] & [DateInputValue, DateInputValue]) \| null | [null, null] |  | Date value |
| `onChange` | (((values: RangeValue<Date>, formatString: [string, string]) => void) & ((dates: RangeDateInputValue) => void)) |  |  | Handler for date range changes |
| `format` | ((string \| CustomFormat<Date> \| (string \| CustomFormat<Date>)[]) & string) |  |  | Date format in input |
| `disabledDate` | (((date: Date) => boolean) & ((currentDate: Date) => boolean)) |  |  | Function to determine if a date is disabled |
| `dropdownClassName` | string |  |  | CSS class for the dropdown |
| `customKeyDown` | ((e: KeyboardEvent<HTMLInputElement>) => void) |  |  | Custom key down handler for input |
| `validDatePattern` | RegExp |  |  | Regular expression pattern for valid date |
| `onDateValuesChange` | ((startDate: string, endDate: string) => void) |  |  | Handler called when date values change |
| `onDateValidationChange` | ((isValid: boolean) => void) |  |  | Handler called when date validation status changes |
| `readonly` | boolean |  |  | Is readonly |
| `validationStatus` | default / error / success |  |  | Validation status |
| `presets` | { title: ReactNode; value: [EventValue<Date>, EventValue<Date>] & [DateInputValue, DateInputValue]; }[] |  |  | Preset date range options |
| `hasResetButton` | boolean |  |  | Flag to indicate if reset button should be present |
| `showTime` | boolean | false |  | To provide an additional time selection |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--basic`
- Range With Time: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--range-with-time`
- Range With Presets: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--range-with-presets`
- Range With Time And Presets: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--range-with-time-and-presets`
- Range With Format: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--range-with-format`
- Color Tokens: `?path=/story/hexa-ui-components-datetime-pickers-rangepicker-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-rangepicker-stories--docs`
