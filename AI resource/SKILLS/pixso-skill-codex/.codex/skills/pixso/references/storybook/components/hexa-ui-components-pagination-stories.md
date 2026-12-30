# Pagination

id: `hexa-ui-components-pagination-stories`
Импорт в React: `import { Pagination } from '@kl/hexa-ui'`

Структурирование большого объема информации, путем ее разделения на отдельные страницы

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `current` | number | 1 |  | Current page number |
| `pageSize` | number | 50 |  | Number of data items per page |
| `disabled` | boolean | false |  | Disabled state |
| `hideOnSinglePage` | boolean | false |  | Whether to hide pager on single page |
| `pageSizeOptions` | string[] | ['20', '50', '100'] |  | Specify the sizeChanger options |
| `showSizeChanger` | boolean | false |  | Determine whether to show pageSize select, it will be true when total > 50 |
| `showLessItems` | boolean |  |  | Show less pagination items: 3 or 5 |
| `jumper` | boolean | false |  | Determine whether you can jump to pages directly |
| `total` | number | 0 |  | Total number of data items, including children, if data is tree-like structure. Set in table if server pagination is used. |
| `totalRoot` | number |  |  | Total number of root data items. Used to calculate the correct number of pages if data is tree-like structure. Equals to **total** if data is a flat array and … |
| `selected` | number | 0 |  | Number of selected data items |
| `selectedRoot` | number |  |  | Number of selected top-level (root) data items. selectedRoot = selected, if dataSource is flat. |
| `showSelected` | boolean | true |  | Show number of selected data items. |
| `onChange` | ((page: number, pageSize: number) => void) |  |  | Called when the page number or pageSize is changed, and it takes the resulting page number and pageSize as its arguments |
| `onShowSizeChange` | ((current: number, size: number) => void) |  |  | Called when pageSize is changed |
| `cursor` | boolean | false |  | Cursor pagination |
| `simple` | boolean | false |  | Simple Table mode. Without total, size changer and quick jumper |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-pagination-stories--basic`
- Simple: `?path=/story/hexa-ui-components-pagination-stories--simple`
- Hide On Single Page: `?path=/story/hexa-ui-components-pagination-stories--hide-on-single-page`
- With Size Changer: `?path=/story/hexa-ui-components-pagination-stories--with-size-changer`
- With Jumper: `?path=/story/hexa-ui-components-pagination-stories--with-jumper`
- Disabled: `?path=/story/hexa-ui-components-pagination-stories--disabled`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-pagination-stories--docs`
