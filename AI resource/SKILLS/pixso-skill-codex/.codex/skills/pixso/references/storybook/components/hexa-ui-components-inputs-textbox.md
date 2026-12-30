# Textbox

id: `hexa-ui-components-inputs-textbox`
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

- Playground: `?path=/story/hexa-ui-components-inputs-textbox--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-inputs-textbox--docs`
