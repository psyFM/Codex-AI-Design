# Alert

id: `hexa-ui-components-alert-stories`
Импорт в React: `import { Alert } from '@kl/hexa-ui'`

Alert — это компонент, который используется для отображения важных уведомлений или сообщений, относящихся ко всему продукту. Основное назначение компонента — привлечение внимания пользователя к критически важной информации, требующей его действия или осведомлённости. Эти уведомления отображаются на всех экранах продукта, располагаясь вверху контентной области страницы, чтобы быть видимыми независимо от того, на какой странице находится пользователь. Alert не пропадает с течением времени.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | error / success / info / warning |  | да | Color mode |
| `closable` | boolean |  |  | If alert can be closed |
| `actions` | Partial<Record<"FIRST_ACTION" \| "SECOND_ACTION", ActionType>> |  |  | Actions set Use the actions prop to let users act on the content in the section message. |
| `onClose` | (() => void) |  |  | Callback on close |
| `width` | string \| number |  |  | Width in pixels |

## Примеры (stories)

- Mode: `?path=/story/hexa-ui-components-alert-stories--mode`
- Action: `?path=/story/hexa-ui-components-alert-stories--action`
- Closable: `?path=/story/hexa-ui-components-alert-stories--closable`
- Children: `?path=/story/hexa-ui-components-alert-stories--children`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-alert-stories--docs`
