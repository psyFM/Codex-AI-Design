# FieldSet

id: `hexa-ui-components-fieldset`
Импорт в React: `import { FieldSet } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `labelPosition` | top / after / before |  |  | Position of the label |
| `gridPreset` | 4fr 8fr / 6fr / 8fr / 12fr / 3fr 6fr / 4fr 6fr / 3fr 8fr |  |  |  |
| `labelType` | default / stretch / full |  |  | Label type |
| `controlWidth` | number |  |  | Custom width of control in px |
| `gridLayout` | string \| { firstCol?: string; secondCol?: string; } \| undefined |  |  | Grid values for grid-template-columns. If it is set, it overrides labelPosition and labelType |
| `className` | string |  |  | Custom class name for wrapper of fields |
| `fieldClassName` | string |  |  | Custom class name for fields |
| `fieldWrapperClassNames` | { labelClassName?: string; controlClassName?: string; } \| undefined |  |  | Custom class name for label and control wrappers of Field |
| `items` | FieldSetItem[] |  | да |  |
| `disabled` | boolean |  |  |  |
| `style` | CSSProperties |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-fieldset--basic`
- Ways To Declare Component: `?path=/story/hexa-ui-components-fieldset--ways-to-declare-component`
- Override Common Styles: `?path=/story/hexa-ui-components-fieldset--override-common-styles`
- Reduced Margin: `?path=/story/hexa-ui-components-fieldset--reduced-margin`
- Disabled: `?path=/story/hexa-ui-components-fieldset--disabled`
- Key Value Mapper: `?path=/story/hexa-ui-components-fieldset--key-value-mapper`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-fieldset--docs`
