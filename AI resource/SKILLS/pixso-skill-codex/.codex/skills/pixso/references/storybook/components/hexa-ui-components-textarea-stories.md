# Textbox

id: `hexa-ui-components-textarea-stories`
Импорт в React: `import { Textbox } from '@kl/hexa-ui'`

Предполагается использование внутри Field. Textbox можно использовать для маркировки по измерению или свойству а так же при категоризации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `onChange` | ((value: string, mask?: IMaskInputProps) => void) |  |  | Handler |
| `onClearClick` | (() => void) |  |  |  |
| `value` | string |  |  | Controlled Value |
| `showClearButton` | boolean |  |  |  |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `validationStatus` | default / error / success |  |  | Validation status |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-textarea-stories--basic`
- State: `?path=/story/hexa-ui-components-textarea-stories--state`
- Validation Status: `?path=/story/hexa-ui-components-textarea-stories--validation-status`
- With Counter: `?path=/story/hexa-ui-components-textarea-stories--with-counter`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-textarea-stories--docs`
