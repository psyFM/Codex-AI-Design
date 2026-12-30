# Grid

id: `hexa-ui-components-layout-grid`
Импорт в React: `import { Grid } from '@kl/hexa-ui'`

Расположение элементов на странице и внутри самостоятельных блоков

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |
| `className` | string |  |  | Custom class name |
| `direction` | string |  |  | Grid direction |
| `layout` | AnyStyledComponent \| LayoutDescriptor |  |  | Layout description or Custom Layout Component |
| `layoutProperty` | LayoutBaseProps |  |  | Layout Properties |
| `cols` | number | 12 |  | Number of columns |
| `gridType` | stretch / fix / sidebar |  |  | Grid width Type, stretch and sidebar are equal. 'fix', 'stretch', 'sidebar' |
| `style` | CSSProperties |  |  |  |
| `withPadding` | boolean |  |  | Enable grid padding from sides |

## Примеры (stories)

- Basic: `?path=/story/hexa-ui-components-layout-grid--basic`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-layout-grid--docs`
