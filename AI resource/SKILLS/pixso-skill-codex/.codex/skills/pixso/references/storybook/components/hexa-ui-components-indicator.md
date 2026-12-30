# Indicator

id: `hexa-ui-components-indicator`
Импорт в React: `import { Indicator } from '@kl/hexa-ui'`

Indicator — компактный цветовой маркер для вторичной информации: статус задачи, приоритет, наличие обновлений, активность пользователя. Размещайте рядом с элементом, состояние которого он передаёт: иконкой, подписью, строкой таблицы, вкладкой или аватаром. Семантические режимы Статус Используйте для отображения текущего статуса задачи или инцидента: new (новый), resolved (закрыт), inProgress (в…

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

- Playground: `?path=/story/hexa-ui-components-indicator--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-indicator--docs`
