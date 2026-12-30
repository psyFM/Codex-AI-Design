# InputPassword

id: `hexa-ui-components-inputs-inputpassword-stories`
Импорт в React: `import { InputPassword } from '@kl/hexa-ui'`

Предполагается использование внутри Field. Textbox можно использовать для маркировки по измерению или свойству а так же при категоризации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `onChange` | ((value: string) => void) |  |  | Handler |
| `value` | string |  |  | Controlled Value |
| `clearBeforeFirstChange` | boolean |  |  | Clear value before first change |
| `validationRules` | ValidationRule[] |  |  | Validation rules |
| `showVisibilityIcon` | boolean |  |  | Show visibility icon |
| `actions` | { tooltip?: string; icon?: ReactNode; mode?: "ai" \| "primary" \| "secondary" \| "tertiary" \| "dangerFilled" \| "dange… |  |  | actions displayed after input password |
| `className` | string |  |  |  |
| `disabled` | boolean |  |  | Disabled |
| `readOnly` | boolean |  |  | Read only |
| `validationStatus` | default / error / success |  |  | Validation status |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-inputs-inputpassword-stories--basic`
- With Validation: `?path=/story/hexa-ui-components-inputs-inputpassword-stories--with-validation`
- With Actions: `?path=/story/hexa-ui-components-inputs-inputpassword-stories--with-actions`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-inputs-inputpassword-stories--docs`
