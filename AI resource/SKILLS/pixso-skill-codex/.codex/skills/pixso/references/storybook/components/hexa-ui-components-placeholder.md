# Placeholder

id: `hexa-ui-components-placeholder`
Импорт в React: `import { Placeholder } from '@kl/hexa-ui'`

Используется для временного отображения пустого состояния или заглушки.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `title` | string |  |  | Title |
| `description` | ReactNode |  |  | Description text |
| `image` | "success" \| "warning" \| "error403" \| "error404" \| "error503" \| "noData" \| "failed" \| "notChecked" \| "noLicense"… |  |  | Image |
| `actionButtons` | ReactNode \| ButtonProps[] |  |  | Action buttons |
| `actionLinks` | LinkProps[] |  |  | Action links |
| `textAlign` | left / right / center | center |  | Description Text alignment |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium | medium |  | Size |
| `mode` | base / filled | base |  | Color mode |
| `className` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Placeholder: `?path=/story/hexa-ui-components-placeholder--placeholder`
- Mode: `?path=/story/hexa-ui-components-placeholder--mode`
- Size: `?path=/story/hexa-ui-components-placeholder--size`
- Image: `?path=/story/hexa-ui-components-placeholder--image`
- Actions: `?path=/story/hexa-ui-components-placeholder--actions`
- Description Formatting: `?path=/story/hexa-ui-components-placeholder--description-formatting`
- Description React Node: `?path=/story/hexa-ui-components-placeholder--description-react-node`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-placeholder--docs`
