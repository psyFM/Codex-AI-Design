# Breadcrumbs

id: `hexa-ui-components-breadcrumbs-stories`
Импорт в React: `import { Breadcrumbs } from '@kl/hexa-ui'`

«Хлебные крошки» оформляются в виде цепочки ссылок в header страницы над заголовком или в верхней части контентной области страницы над всем конетентом

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium | medium |  | Size |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `routes` | Route[] | [] |  | Array of routes for breadcrumbs |

## Примеры (stories)

- With More Button: `?path=/story/hexa-ui-components-breadcrumbs-stories--with-more-button`
- With Routing: `?path=/story/hexa-ui-components-breadcrumbs-stories--with-routing`
- Size: `?path=/story/hexa-ui-components-breadcrumbs-stories--size`
- Color Tokens: `?path=/story/hexa-ui-components-breadcrumbs-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-breadcrumbs-stories--docs`
