# PageHeader

id: `hexa-ui-components-pageheader-stories`
Импорт в React: `import { PageHeader } from '@kl/hexa-ui'`

Page header — компонент, который используется для отображения шапки страницы. Содержит набор элементов, которые могут отображаться/скрываться в зависимости от необходимости

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `breadcrumbs` | BreadcrumbsProps |  |  |  |
| `description` | string |  |  |  |
| `elementAfter` | ReactNode |  |  |  |
| `iconBefore` | ReactNode |  |  |  |
| `tagsAfter` | TagProps[] \| ReactElement<TagProps, string \| JSXElementConstructor<any>>[] |  |  |  |
| `title` | string |  |  |  |
| `className` | string |  |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-pageheader-stories--basic`
- With Navigation: `?path=/story/hexa-ui-components-pageheader-stories--with-navigation`
- With Icon And Action: `?path=/story/hexa-ui-components-pageheader-stories--with-icon-and-action`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-pageheader-stories--docs`
