# SegmentedButton

id: `hexa-ui-components-segmentedbutton-stories`
Импорт в React: `import { SegmentedButton } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `mode` | purple / grey / marina / red / marengo / emerald / orange / yellow / violet / grass |  |  | @deprecated Not used, always defaults to marina |
| `size` | string |  |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `type` | checkbox / radio | radio |  | @deprecated Checkbox or radio behavior the default is radio if checkbox behavior is needed, use ToggleButtonGroup |
| `isStretch` | boolean |  |  | Is SegmentedButton stretched to the full container's width |
| `disabled` | boolean |  |  | Is disabled |
| `items` | SegmentedButtonOption[] |  | да | Array of options |
| `value` | string[] |  | да | Controlled array value of selected options |
| `onChange` | (value: string[]) => void |  | да | Handler |
| `className` | string |  |  | Custom class name of the container |
| `style` | CSSProperties |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-segmentedbutton-stories--basic`
- Disabled: `?path=/story/hexa-ui-components-segmentedbutton-stories--disabled`
- Stretched: `?path=/story/hexa-ui-components-segmentedbutton-stories--stretched`
- Overflow: `?path=/story/hexa-ui-components-segmentedbutton-stories--overflow`
- Prevent Change Value: `?path=/story/hexa-ui-components-segmentedbutton-stories--prevent-change-value`
- Color Tokens: `?path=/story/hexa-ui-components-segmentedbutton-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-segmentedbutton-stories--docs`
