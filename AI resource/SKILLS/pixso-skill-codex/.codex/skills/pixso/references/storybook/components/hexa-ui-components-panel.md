# Panel

id: `hexa-ui-components-panel`
Импорт в React: `import { Panel } from '@kl/hexa-ui'`

Панель может располагаться на уровне контента и при раскрытии сдвигать контентную область. Панель может располагаться над уровнем контента и при раскрытии перекрывать контентную область. Например, в графах панель находится на уровне контролов и сдвигает их, а также над уровнем самого графа и перекрывает его.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `children` | ReactNode |  |  | Panel body content |
| `className` | string |  |  | Css class |
| `resizeHandle` | left / right / top / bottom | left |  | Resize control position |
| `resizable` | boolean | false |  | Panel is resizable |
| `closable` | boolean | true |  | Panel is closable |
| `minimizable` | boolean | false |  | Panel is minimizable |
| `minimized` | boolean |  |  | Panel is minimized |
| `onMinimize` | ((minimized: boolean) => void) |  |  | Panel minimized callback |
| `onClose` | (() => void) |  |  | Callback on close |
| `open` | boolean | true |  | Panel is open |
| `title` | string |  |  | Panel title text |
| `titleSize` | small / medium / large | large |  | Panel title size |
| `sectionBottom` | ReactNode |  |  | Panel section bottom with ReactNode |
| `elementAfter` | ReactNode |  |  | Panel element after title with ReactNode |
| `initialSize` | number |  |  | Initial panel size |
| `padding` | medium / large | large |  | Initial padding size |
| `parentLayout` | boolean |  |  | Panel layout for children panels |
| `onResize` | ((panelSize: number) => void) |  |  | A callback when resizing the panel |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Single Panel: `?path=/story/hexa-ui-components-panel--single-panel`
- Minimizable Panel: `?path=/story/hexa-ui-components-panel--minimizable-panel`
- Section Bottom: `?path=/story/hexa-ui-components-panel--section-bottom`
- Element After Title: `?path=/story/hexa-ui-components-panel--element-after-title`
- Headers: `?path=/story/hexa-ui-components-panel--headers`
- Variations: `?path=/story/hexa-ui-components-panel--variations`
- Medium Padding: `?path=/story/hexa-ui-components-panel--medium-padding`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-panel--docs`
