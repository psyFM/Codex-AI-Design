# QuickFilter

id: `hexa-ui-components-quickfilter`
Импорт в React: `import { QuickFilter } from '@kl/hexa-ui'`

Quick filter — это набор предопределенных фильтров, адаптированных под наиболее частые сценарии использования. Quick filter позволяет быстро выбирать и применять фильтры с минимальными усилиями, предоставляя мгновенную обратную связь.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `className` | string |  |  | Custom class name |
| `filters` | QuickFilterItem[] |  | да | Filters array |
| `labelPosition` | top / before | before |  | Label position |
| `disabled` | boolean |  |  | Disabled state |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Quick Filter: `?path=/story/hexa-ui-components-quickfilter--quick-filter`
- With Table: `?path=/story/hexa-ui-components-quickfilter--with-table`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-quickfilter--docs`
