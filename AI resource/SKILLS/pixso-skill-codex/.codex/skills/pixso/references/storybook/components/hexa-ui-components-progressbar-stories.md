# ProgressBar

id: `hexa-ui-components-progressbar-stories`
Импорт в React: `import { ProgressBar } from '@kl/hexa-ui'`

Progress bar — компонент, предназначенный для отображения прогресса выполнения какого-либо процесса или для графического отображения количественного показателя.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | success / warning / accent / critical / purple / orange / violet / grass / neutralBold / neutralSubtle / coldgray | accent |  | Color mode |
| `size` | small / medium / large | medium |  | Size |
| `variant` | linear / circular | linear |  | Shape of the progress bar |
| `track` | number | 0 |  | Size of active progress bar (from 0% to 100%) |
| `background` | boolean | true |  | Whether background is visible |
| `width` | number |  |  | Width in pixels |
| `className` | string |  |  | Custom class name |
| `style` | CSSProperties |  |  | Custom inline styles |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Mode: `?path=/story/hexa-ui-components-progressbar-stories--mode`
- Size: `?path=/story/hexa-ui-components-progressbar-stories--size`
- Variant: `?path=/story/hexa-ui-components-progressbar-stories--variant`
- Circular: `?path=/story/hexa-ui-components-progressbar-stories--circular`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-progressbar-stories--docs`
