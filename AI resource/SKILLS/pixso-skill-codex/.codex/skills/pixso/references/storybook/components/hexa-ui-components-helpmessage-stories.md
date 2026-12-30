# HelpMessage

id: `hexa-ui-components-helpmessage-stories`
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

- Error: `?path=/story/hexa-ui-components-helpmessage-stories--error`
- Warning: `?path=/story/hexa-ui-components-helpmessage-stories--warning`
- Success: `?path=/story/hexa-ui-components-helpmessage-stories--success`
- Common: `?path=/story/hexa-ui-components-helpmessage-stories--common`
- All Modes: `?path=/story/hexa-ui-components-helpmessage-stories--all-modes`
- Color Tokens: `?path=/story/hexa-ui-components-helpmessage-stories--color-tokens`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-helpmessage-stories--docs`
