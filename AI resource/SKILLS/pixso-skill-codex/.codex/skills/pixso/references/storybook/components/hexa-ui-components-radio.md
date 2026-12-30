# Radio

id: `hexa-ui-components-radio`
Импорт в React: `import { Radio } from '@kl/hexa-ui'`

Radio — группа радиокнопок для выбора одной опции из взаимоисключающего набора Radio применяется там, где пользователь должен выбрать ровно одну опцию из нескольких взаимоисключающих вариантов: тип отчёта, режим работы, способ доставки. Список вариантов должен быть полным и понятным — пользователь видит все доступные опции сразу, без раскрытия. Для выбора нескольких значений из набора используйте…

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `vertical` | boolean |  |  | If orientation is vertical |
| `disabled` | boolean |  |  | Is disabled |
| `readonly` | boolean |  |  | Is readonly |
| `invalid` | boolean |  |  | Is invalid |
| `role` | string |  |  | HTML role |
| `options` | RadioOption[] |  | да | Array of options |
| `getPopupContainer` | ((triggerNode: HTMLElement) => HTMLElement) |  |  | Popup container for tooltips |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-radio--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-radio--docs`
