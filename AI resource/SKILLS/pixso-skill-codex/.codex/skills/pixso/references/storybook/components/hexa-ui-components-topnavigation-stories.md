# TopNavigation

id: `hexa-ui-components-topnavigation-stories`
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

- Basic: `?path=/story/hexa-ui-components-topnavigation-stories--basic`
- With Centered Element / Button: `?path=/story/hexa-ui-components-topnavigation-stories--with-centered-element-button`
- With Centered Element / HorizontalNav: `?path=/story/hexa-ui-components-topnavigation-stories--with-centered-element-horizontal-nav`
- With Content Right: `?path=/story/hexa-ui-components-topnavigation-stories--with-content-right`
- With User Status: `?path=/story/hexa-ui-components-topnavigation-stories--with-user-status`
- In Scrollable Layout: `?path=/story/hexa-ui-components-topnavigation-stories--in-scrollable-layout`
- Color Tokens: `?path=/story/hexa-ui-components-topnavigation-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-topnavigation-stories--docs`
