# Status

id: `hexa-ui-components-status`
Импорт в React: `import { Status } from '@kl/hexa-ui'`

В компоненте используется либо иконка, либо индикатор.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `icon` | ReactNode |  |  | Icon - if not set indicator is used |
| `label` | string |  |  | Label |
| `className` | string |  |  | Custom class |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | default / high / low / info / medium / not-active / new / update / inProgress / resolved / inIncident / critical / posi… | default |  | Color mode |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-status--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-status--docs`
