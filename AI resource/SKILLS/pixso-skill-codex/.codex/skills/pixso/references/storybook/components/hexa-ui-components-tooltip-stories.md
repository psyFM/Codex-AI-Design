# Tooltip

id: `hexa-ui-components-tooltip-stories`
Импорт в React: `import { Tooltip } from '@kl/hexa-ui'`

Элемент появляется при наведении на родительский элемент, к которому присвоен Tooltip

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  |  |
| `style` | CSSProperties |  |  |  |
| `children` | ReactNode |  |  |  |
| `overlay` | ReactNode \| RenderFunction |  |  |  |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  |  |
| `builtinPlacements` | BuildInPlacements |  |  |  |
| `openClassName` | string |  |  |  |
| `arrowPointAtCenter` | boolean |  |  |  |
| `autoAdjustOverflow` | boolean \| AdjustOverflow |  |  |  |
| `placement` | left / right / topLeft / top / topRight / bottomLeft / bottom / bottomRight / leftTop / leftBottom / rightTop / rightBo… | top |  | Placement |
| `defaultAlign` | boolean | false |  | Should fall back to default align config |
| `text` | ReactNode \| RenderFunction |  | да | Tooltip content |
| `theme` | light / dark |  |  | Custom theme |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-tooltip-stories--basic`
- With Text Component: `?path=/story/hexa-ui-components-tooltip-stories--with-text-component`
- With Disabled Component: `?path=/story/hexa-ui-components-tooltip-stories--with-disabled-component`
- Within Scrollable Container: `?path=/story/hexa-ui-components-tooltip-stories--within-scrollable-container`
- Performance Example: `?path=/story/hexa-ui-components-tooltip-stories--performance-example`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-tooltip-stories--docs`
