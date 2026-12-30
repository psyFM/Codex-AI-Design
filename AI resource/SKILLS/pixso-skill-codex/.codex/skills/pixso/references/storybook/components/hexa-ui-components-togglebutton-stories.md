# ToggleButton

id: `hexa-ui-components-togglebutton-stories`
Импорт в React: `import { ToggleButton } from '@kl/hexa-ui'`

Компонент ToggleButton предназначен для управления состояниями внутри интерфейса, где требуется переключение между несколькими взаимосвязанными вариантами

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `id` | string |  |  |  |
| `disabled` | boolean |  |  | Disables the control. |
| `loading` | boolean |  |  | Shows a loading state. |
| `onChange` | ((value: string, checked: boolean) => void) |  |  | Change handler. |
| `className` | string |  |  | Custom class name. |
| `size` | extraSmall / small / medium | medium |  | Visual size of the control. |
| `style` | CSSProperties |  |  | Inline styles for the wrapper. |
| `iconBefore` | ReactNode |  |  | Icon rendered before the text. |
| `elementAfter` | ReactNode |  |  | Element rendered after the text. |
| `mode` | purple / grey / marina / red / marengo / emerald / orange / yellow / violet / grass | marina |  | Color mode used when the control is selected. |
| `theme` | light / dark |  |  | Custom theme injection. |
| `tooltip` | string |  |  | Tooltip content shown on hover/focus. |
| `text` | string |  |  |  |
| `value` | string |  | да | Value that identifies this button |
| `selected` | boolean |  |  | Is selected |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-togglebutton-stories--basic`
- Mode: `?path=/story/hexa-ui-components-togglebutton-stories--mode`
- Size: `?path=/story/hexa-ui-components-togglebutton-stories--size`
- Icon Only: `?path=/story/hexa-ui-components-togglebutton-stories--icon-only`
- ToggleButtonGroup: `?path=/story/hexa-ui-components-togglebutton-stories--button-group-with-controls`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-togglebutton-stories--docs`
