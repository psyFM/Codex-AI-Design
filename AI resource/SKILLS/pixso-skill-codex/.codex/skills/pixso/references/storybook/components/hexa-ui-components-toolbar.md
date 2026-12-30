# Toolbar

id: `hexa-ui-components-toolbar`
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

- Playground: `?path=/story/hexa-ui-components-toolbar--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-toolbar--docs`
