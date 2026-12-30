# HelpMessage

id: `hexa-ui-components-helpmessage`
Импорт в React: `import { HelpMessage } from '@kl/hexa-ui'`

Вывод текстового значения или состояния UI-элементов

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `text` | ReactNode |  |  | Displayed text (instead of count) |
| `className` | string |  |  | Custom class name |
| `mode` | error / success / warning / common | common |  | Color mode |
| `size` | small / medium | small |  | Size mode |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-helpmessage--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-helpmessage--docs`
