# PageHeader

id: `hexa-ui-components-pageheader`
Импорт в React: `import { PageHeader } from '@kl/hexa-ui'`

PageHeader — шапка страницы с контекстом, заголовком и действиями PageHeader используйте в начале самостоятельной страницы или крупного раздела, когда пользователю нужно быстро понять текущий контекст, название экрана и доступное основное действие. Хлебные крошки помогают сохранить связь с уровнем навигации, а короткое пояснение — уточнить назначение раздела. Не превращайте шапку в панель со…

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

- Playground: `?path=/story/hexa-ui-components-pageheader--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-pageheader--docs`
