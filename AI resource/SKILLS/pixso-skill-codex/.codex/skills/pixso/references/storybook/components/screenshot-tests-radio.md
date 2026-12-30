# Radio

id: `screenshot-tests-radio`
Импорт в React: `import { Radio } from '@kl/hexa-ui'`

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

- States: `?path=/story/screenshot-tests-radio--states`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/screenshot-tests-radio--docs`
