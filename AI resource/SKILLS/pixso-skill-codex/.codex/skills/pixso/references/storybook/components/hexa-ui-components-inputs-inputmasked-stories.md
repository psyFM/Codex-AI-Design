# InputMasked

id: `hexa-ui-components-inputs-inputmasked-stories`
Импорт в React: `import { InputMasked } from '@kl/hexa-ui'`

Предполагается использование внутри Field. Textbox можно использовать для маркировки по измерению или свойству а так же при категоризации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `value` | string |  |  | Controlled Value |
| `className` | string |  |  |  |
| `kl-id` | string |  |  |  |
| `onChange` | ((value: string, mask?: IMaskInputProps) => void) |  |  | Handler |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `onClearClick` | (() => void) |  |  |  |
| `showClearButton` | boolean |  |  |  |
| `validationStatus` | default / error / success |  |  | Validation status |
| `maskOptions` | IMaskInputProps |  |  | Mask options |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-inputs-inputmasked-stories--basic`
- Common Masks: `?path=/story/hexa-ui-components-inputs-inputmasked-stories--common-masks`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-inputs-inputmasked-stories--docs`
