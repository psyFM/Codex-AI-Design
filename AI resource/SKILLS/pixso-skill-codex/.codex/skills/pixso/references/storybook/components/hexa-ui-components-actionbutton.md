# ActionButton

id: `hexa-ui-components-actionbutton`
Импорт в React: `import { ActionButton } from '@kl/hexa-ui'`

ActionButton — компактная кнопка действия с иконкой, опциональной подписью и дополнительным контентом ActionButton — компактное действие второго порядка в ограниченном пространстве: закрытие Modal , Panel , Card , Alert и Notification , очистка значения в Search и полях ввода, снятие Tag или Chip , операции в строке Menu или Select , действия в шапке Card и в панели фильтров таблицы,…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `icon` | ReactNode |  |  | Icon component instead of default "cross" icon |
| `noIcon` | boolean | false |  | Without icon |
| `interactive` | boolean | true |  | @deprecated Use icon instead of a non-interactive ActionButton |
| `elementAfter` | ReactNode |  |  | Any react node after all * |
| `_wrapInSpan` | boolean | false |  | Use span instead of button * |
| `theme` | light / dark |  |  | Custom theme |
| `size` | small / medium / large | medium |  | Size |
| `mode` | ghost / ghostInverted / filled / filledInverted / onLight | ghost |  | Color mode, mode `filledInverted` is deprecated |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-actionbutton--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-actionbutton--docs`
