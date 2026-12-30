# Submenu

id: `hexa-ui-components-submenu-stories`
Импорт в React: `import { Submenu } from '@kl/hexa-ui'`

Submenu — технический компонент, который используется для отображения блока вертикальной навигации в сайдбаре. Самостоятельно не используется.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `items` | SubmenuItemProps[] |  | да | Array of submenu items |
| `defaultActiveKey` | string |  |  | Initial submenu item key, if activeKey is not set |
| `activeKey` | string |  |  | Current submenu item key |
| `onChange` | ((activeKey: string) => void) |  |  | Callback executed when active submenu item is changed |
| `truncateText` | boolean |  |  | Should truncate text if the text is too long |
| `collapseOnTextClick` | boolean |  |  | Should collapse submenu item tree when clicking on its text |
| `elementBefore` | ReactNode |  |  | Element before |
| `elementAfter` | ReactNode |  |  | Element after |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-submenu-stories--basic`
- Controllable Active Key: `?path=/story/hexa-ui-components-submenu-stories--controllable-active-key`
- Submenu Row: `?path=/story/hexa-ui-components-submenu-stories--submenu-row`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-submenu-stories--docs`
