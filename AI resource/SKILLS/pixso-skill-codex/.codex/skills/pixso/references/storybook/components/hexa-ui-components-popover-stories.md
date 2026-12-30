# Popover

id: `hexa-ui-components-popover-stories`
Импорт в React: `import { Popover } from '@kl/hexa-ui'`

Элемент появляется при наведении на родительский элемент, к которому присвоен Popover

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  |  |
| `style` | CSSProperties |  |  |  |
| `children` | ReactNode |  |  |  |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  |  |
| `builtinPlacements` | BuildInPlacements |  |  |  |
| `openClassName` | string |  |  |  |
| `arrowPointAtCenter` | boolean |  |  |  |
| `autoAdjustOverflow` | boolean \| AdjustOverflow |  |  |  |
| `content` | ReactNode \| RenderFunction |  |  |  |
| `placement` | left / right / topLeft / top / topRight / bottomLeft / bottom / bottomRight / leftTop / leftBottom / rightTop / rightBo… | top |  | Popover position relative to the target |
| `shouldLimitSize` | boolean | true |  | Should set max width and max height |
| `width` | number |  |  | Width |
| `height` | number |  |  | Height |
| `theme` | light / dark |  |  | Custom theme |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-popover-stories--basic`
- Positions: `?path=/story/hexa-ui-components-popover-stories--positions`
- Within Scrollable Container: `?path=/story/hexa-ui-components-popover-stories--within-scrollable-container`
- With Sticky Tabs: `?path=/story/hexa-ui-components-popover-stories--with-sticky-tabs`
- Three Ways To Trigger: `?path=/story/hexa-ui-components-popover-stories--three-ways-to-trigger`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-popover-stories--docs`
