# Calendar

id: `hexa-ui-components-datetime-pickers-datepicker-stories`
Импорт в React: `import { Calendar } from '@kl/hexa-ui'`

Интерактивный компонент выбора даты. В качестве основы используется стилизованный компонент `DatePicker` из `antd`, который, в свою очередь, построен на `rc-picker`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `showTime` | boolean | false |  | Show time selection |
| `presets` | { title: ReactNode; value: Date; }[] |  |  | Presets for quick selection |
| `value` | DateInputValue | null |  | Value |
| `readonly` | boolean |  |  | Is readonly |
| `validationStatus` | default / error / success |  |  | Validation status |
| `showToday` | boolean |  |  | Show today button |
| `onPickerClose` | (() => void) |  |  | Called when the date picker dropdown is closed |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--basic`
- With Time: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--with-time`
- With Preset: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--with-preset`
- With Preset And Time: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--with-preset-and-time`
- With Disabled: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--with-disabled`
- Color Tokens: `?path=/story/hexa-ui-components-datetime-pickers-datepicker-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-datepicker-stories--docs`
