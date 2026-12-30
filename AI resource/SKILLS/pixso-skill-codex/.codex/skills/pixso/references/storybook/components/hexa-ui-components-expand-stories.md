# Expand

id: `hexa-ui-components-expand-stories`
Импорт в React: `import { Expand } from '@kl/hexa-ui'`

В свернутом состоянии отображается часть контента, а при нажатии на интерактивный элемент контентная область раскрывается, показывая содержимое полностью.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `children` | ReactNode |  |  |  |
| `className` | string |  |  |  |
| `textToExpand` | string |  |  |  |
| `textToCollapse` | string |  |  |  |
| `collapsedHeight` | number | 64 |  |  |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- With Text: `?path=/story/hexa-ui-components-expand-stories--with-text`
- Short Content: `?path=/story/hexa-ui-components-expand-stories--short-content`
- Collapsed Height: `?path=/story/hexa-ui-components-expand-stories--collapsed-height`
- Custom Labels: `?path=/story/hexa-ui-components-expand-stories--custom-labels`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-expand-stories--docs`
