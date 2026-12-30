# Toolbar

id: `hexa-ui-components-toolbar-stories`
Импорт в React: `import { Toolbar } from '@kl/hexa-ui'`

Панель инструментов используется сверху от оcновной таблицы.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `left` | ToolbarItems<ToolbarItemKey>[] |  |  | Items in left part |
| `styleLeft` | CSSProperties |  |  | Style properties for items in left part |
| `right` | ToolbarItems<ToolbarItemKey>[] |  |  | Items in right part |
| `styleRight` | CSSProperties |  |  | Style properties for items in right part |
| `leftLimit` | number | 4 |  | Limit of left part items |
| `sticky` | number |  |  | Sticky position |
| `autoDropdown` | boolean |  |  | Automatic dropdown enabled |
| `children` | ReactNode |  |  | React children |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-toolbar-stories--basic`
- Filter With Indicator: `?path=/story/hexa-ui-components-toolbar-stories--filter-with-indicator`
- Auto Dropdown Inside Flex Sidebar: `?path=/story/hexa-ui-components-toolbar-stories--auto-dropdown-inside-flex-sidebar`
- Test Attributes: `?path=/story/hexa-ui-components-toolbar-stories--test-attributes`
- Import Export Button: `?path=/story/hexa-ui-components-toolbar-stories--import-export-button`
- With Left Limit: `?path=/story/hexa-ui-components-toolbar-stories--with-left-limit`
- Auto Dropdown: `?path=/story/hexa-ui-components-toolbar-stories--auto-dropdown`
- With Collapsible Search: `?path=/story/hexa-ui-components-toolbar-stories--with-collapsible-search`
- Variations: `?path=/story/hexa-ui-components-toolbar-stories--variations`
- With Custom Elements: `?path=/story/hexa-ui-components-toolbar-stories--with-custom-elements`
- With Tooltip: `?path=/story/hexa-ui-components-toolbar-stories--with-tooltip`
- Color Tokens: `?path=/story/hexa-ui-components-toolbar-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-toolbar-stories--docs`
