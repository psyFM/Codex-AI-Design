# InputNumber

id: `hexa-ui-components-inputs-inputnumber`
Импорт в React: `import { InputNumber } from '@kl/hexa-ui'`

Предполагается использование внутри Field. Textbox можно использовать для маркировки по измерению или свойству а так же при категоризации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `onChange` | ((value: string \| number) => void) |  |  | The callback triggered when the value is changed |
| `controls` | any |  |  | (optional) Icons for controls |
| `integerOnly` | boolean |  |  | Allow input of integers only |
| `allowEmpty` | boolean |  |  | Allow input have not the value |
| `value` | string \| number |  |  | Controlled Value |
| `min` | number |  |  | The min value |
| `max` | number |  |  | The max value |
| `prefix` | string |  |  | Prefix before the value |
| `suffix` | string |  |  | Suffix after the value |
| `useGrouping` | boolean |  |  | Enable locale-based digit grouping |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `validationStatus` | default / error / success |  |  | Validation status |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-inputs-inputnumber--playground`
- Digit Grouping: `?path=/story/hexa-ui-components-inputs-inputnumber--grouping`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-inputs-inputnumber--docs`
