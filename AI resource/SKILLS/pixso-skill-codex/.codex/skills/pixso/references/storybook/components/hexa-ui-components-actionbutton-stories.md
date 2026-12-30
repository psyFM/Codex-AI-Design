# ActionButton

id: `hexa-ui-components-actionbutton-stories`
Импорт в React: `import { ActionButton } from '@kl/hexa-ui'`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `icon` | ReactNode |  |  | Icon component instead of default "cross" icon |
| `noIcon` | boolean | false |  | Without icon |
| `interactive` | boolean | true |  | @deprecated Use icon instead of a non-interactive ActionButton |
| `elementAfter` | ReactNode |  |  | Any react node after all * |
| `_wrapInSpan` | boolean | false |  | Use span instead of button * |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium / large | medium |  | Size |
| `mode` | ghost / ghostInverted / filled / filledInverted / onLight | ghost |  | Color mode, mode `filledInverted` is deprecated |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-actionbutton-stories--basic`
- With Icon: `?path=/story/hexa-ui-components-actionbutton-stories--with-icon`
- With Label: `?path=/story/hexa-ui-components-actionbutton-stories--with-label`
- With Element After: `?path=/story/hexa-ui-components-actionbutton-stories--with-element-after`
- Color Tokens: `?path=/story/hexa-ui-components-actionbutton-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-actionbutton-stories--docs`
