# TopNavigation

id: `hexa-ui-components-topnavigation`
Импорт в React: `import { TopNavigation } from '@kl/hexa-ui'`

Верхняя панель, область навигации приложения.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | Css class |
| `logo` | ReactNode |  | да | Product logo on left part |
| `title` | string |  | да | Product title after logo on left part |
| `accountMenuProps` | AccountMenuProps |  |  | Props for account menu |
| `elementCentered` | { type: "button" \| "horizontalNavigation"; buttonConfig?: CenterButtonProps; horizontalNavigationConfig?: HorizontalNa… |  |  | Config for center element |
| `contentRight` | ReactNode |  |  |  |
| `notificationButtonProps` | NotificationButtonConfigProps |  |  | Props for notification button on right part |
| `notificationIndicator` | boolean |  |  | @deprecated Use `notificationButtonProps` instead |
| `titleLinkURL` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-topnavigation--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-topnavigation--docs`
