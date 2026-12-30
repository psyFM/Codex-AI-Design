# Anchor

id: `deprecated-anchor`
Импорт в React: `import { Anchor } from '@kl/hexa-ui'`

Переключения в одном окне, между несколькими табами

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `affix` | boolean |  |  | Fixed mode of Anchor |
| `bounds` | number |  |  | Bounding distance of anchor area |
| `getContainer` | (() => HTMLElement) |  |  | Scrolling container |
| `getCurrentAnchor` | ((activeLink?: string) => string) |  |  | Customize the anchor highlight |
| `offsetTop` | number |  |  | Pixels to offset from top when calculating position of scroll |
| `showInkInFixed` | boolean |  |  | Whether show ink-balls when affix={false} |
| `targetOffset` | number |  |  | Anchor scroll offset, default as offsetTop |
| `onChange` | ((currentActiveLink?: string) => void) |  |  | Listening for anchor link change |
| `onClick` | ((e: MouseEvent<HTMLElement, MouseEvent>, link: AnchorLinkProps) => void) |  |  | Set the handler to handle click event |
| `items` | AnchorLinkProps[] |  | да | Anchor links |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/deprecated-anchor--basic`
- Color Tokens: `?path=/story/deprecated-anchor--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/deprecated-anchor--docs`
