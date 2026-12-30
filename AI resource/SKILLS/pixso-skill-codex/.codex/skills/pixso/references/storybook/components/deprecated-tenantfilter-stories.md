# TenantFilter

id: `deprecated-tenantfilter-stories`
Импорт в React: `import { TenantFilter } from '@kl/hexa-ui'`

Компонент TenantFilter предназначен для фильтрации данных по тенантам. `runtime.trigger('interface.tenant-filter.toggle', params)` - вызов из кодов NWC. `runtime.app.features.tenantFilter.openTenantFilter(params)` - вызов из плагинов. `params: {treeData, defaultCheckedKeys, handler}`

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `data` | TenantFilterTreeDataItem[] | [] |  | Tree data |
| `defaultSelectedKeys` | string[] |  | да | Keys of the default selected items |
| `allTenantsKeys` | string[] |  | да | All tenant keys |
| `applyHandler` | ((keys: string[]) => void) | () => undefined |  | Called when the apply button is clicked |
| `className` | string |  |  | Custom class name |
| `titleText` | string |  |  | Title |
| `counterText` | string |  |  | Text displayed next to the counter of selected items in the tree |
| `buttonText` | string |  |  | Text of the apply button |
| `withButton` | boolean | false |  | Whether to show button |
| `withSearch` | boolean | true |  | Whether to show search |
| `withIcon` | boolean | false |  | Whether to show icon |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/deprecated-tenantfilter-stories--basic`
- With All Selected Tenants: `?path=/story/deprecated-tenantfilter-stories--with-all-selected-tenants`
- With All Some Tenants: `?path=/story/deprecated-tenantfilter-stories--with-all-some-tenants`
- Flat List: `?path=/story/deprecated-tenantfilter-stories--flat-list`
- Without Search: `?path=/story/deprecated-tenantfilter-stories--without-search`
- Without Header: `?path=/story/deprecated-tenantfilter-stories--without-header`
- With Button: `?path=/story/deprecated-tenantfilter-stories--with-button`
- Change Component Theme: `?path=/story/deprecated-tenantfilter-stories--change-component-theme`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/deprecated-tenantfilter-stories--docs`
