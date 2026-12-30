# StatusCard

id: `hexa-ui-components-statuscard-stories`
Импорт в React: `import { StatusCard } from '@kl/hexa-ui'`

Status card — компонент, предназначенный для явного отображения статуса сущности или устройства.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `title` | string |  |  | Card title |
| `description` | ReactNode |  |  | Card description |
| `actions` | ButtonProps[] |  |  | Action buttons |
| `image` | boolean | true |  | Whether to show the image |
| `iconVariant` | default / shield | default |  | Icon variant |
| `width` | number |  |  | Width in pixels |
| `children` | ReactNode |  |  | React children |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | error / success / warning / critical / unknown |  | да | Color mode |
| `size` | small / medium / large |  |  | Size |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Mode: `?path=/story/hexa-ui-components-statuscard-stories--mode`
- Size: `?path=/story/hexa-ui-components-statuscard-stories--size`
- With Actions: `?path=/story/hexa-ui-components-statuscard-stories--with-actions`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-statuscard-stories--docs`
