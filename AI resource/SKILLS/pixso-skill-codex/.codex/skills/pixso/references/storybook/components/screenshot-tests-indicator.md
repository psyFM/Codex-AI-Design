# Indicator

id: `screenshot-tests-indicator`
Импорт в React: `import { Indicator } from '@kl/hexa-ui'`

Компонент для цветовой индикации.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `border` | boolean |  |  | Show border |
| `borderBackground` | string |  |  | Change border color if border={true} |
| `className` | string |  |  |  |
| `mode` | high / low / info / medium / accent / not-active / new / update / inProgress / resolved / inIncident / critical / posit… |  |  | Color mode |
| `theme` | light / dark |  |  | Custom theme |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- States: `?path=/story/screenshot-tests-indicator--states`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/screenshot-tests-indicator--docs`
