# Calendar

id: `hexa-ui-components-datetime-pickers-datepicker`
Импорт в React: `import { Calendar } from '@kl/hexa-ui'`

DatePicker — поле выбора даты с календарём, маской ввода и опциональным выбором времени DatePicker применяют в формах, фильтрах и панелях настроек, когда пользователю нужно указать конкретную дату или момент времени: период отчёта, срок действия, дату события. Поле сочетается с подписями Field , группировкой в Grid и сообщениями об ошибке рядом с полем. Для интервала «с — по» в макетах…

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

- Playground: `?path=/story/hexa-ui-components-datetime-pickers-datepicker--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-datetime-pickers-datepicker--docs`
