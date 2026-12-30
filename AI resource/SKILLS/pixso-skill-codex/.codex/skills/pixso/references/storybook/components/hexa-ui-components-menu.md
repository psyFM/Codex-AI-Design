# Menu

id: `hexa-ui-components-menu`
Импорт в React: `import { Menu } from '@kl/hexa-ui'`

Боковая панель, область навигации приложения.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `onCollapse` | ((collapsed: boolean, type: CollapseType) => void) \| ((value: boolean) => void) |  |  |  |
| `kl-id` | string |  |  |  |
| `applyAppTheme` | boolean |  |  |  |
| `beforeItems` | NavItemData[] |  |  |  |
| `favItems` | NavItemData[] |  |  |  |
| `favsExpanded` | boolean |  |  |  |
| `navItems` | NavItemData[] |  |  |  |
| `navUserItems` | NavItemData[] |  |  |  |
| `submenuMarginActive` | boolean |  |  |  |
| `submenuItems` | SubmenuItemProps[] |  |  | not ready to use in production |
| `onItemsChanged` | VoidFunction |  |  |  |
| `onFavChanged` | OnFavChangedCallback |  |  |  |
| `onFavToggle` | OnFavToggleCallback |  |  |  |
| `pinIcon` | ReactNode |  |  |  |
| `unpinIcon` | ReactNode |  |  |  |
| `favIcon` | ReactNode |  |  |  |
| `minimizerBottom` | boolean |  |  |  |

## Примеры (stories)

- Menu: `?path=/story/hexa-ui-components-menu--menu`
- Without Logo: `?path=/story/hexa-ui-components-menu--without-logo`
- WithPanel: `?path=/story/hexa-ui-components-menu--with-panel`
- Minimizer Bottom: `?path=/story/hexa-ui-components-menu--minimizer-bottom`
- Dark: `?path=/story/hexa-ui-components-menu--dark`
- Color Tokens: `?path=/story/hexa-ui-components-menu--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-menu--docs`
