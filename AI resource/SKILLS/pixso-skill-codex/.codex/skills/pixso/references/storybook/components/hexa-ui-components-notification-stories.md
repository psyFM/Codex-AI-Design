# Notification

id: `hexa-ui-components-notification-stories`
Импорт в React: `import { Notification } from '@kl/hexa-ui'`

Чтобы показать уведомление необходимо вызвать функцию `openNotification`. Так же необходимо отрендерить компонент `Notification`. В dom ноду стого компонента будут складыватьсс все уведомленис.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `id` | string | generateId() |  |  |
| `noIcon` | boolean |  |  | Don't show first icon |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Mode: `?path=/story/hexa-ui-components-notification-stories--mode`
- With Action Button: `?path=/story/hexa-ui-components-notification-stories--with-action-button`
- No Icon: `?path=/story/hexa-ui-components-notification-stories--no-icon`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-notification-stories--docs`
