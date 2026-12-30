# SectionMessage

id: `hexa-ui-components-sectionmessage`
Импорт в React: `import { SectionMessage } from '@kl/hexa-ui'`

Используется для инлайн уведомлений. Размещается в теле страницы, Section Message не пропадает с течением времени.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `kl-id` | string |  |  |  |
| `theme` | light / dark |  |  | Custom theme |
| `mode` | error / success / info / warning | info |  | Color mode |
| `closable` | boolean | true |  | If alert can be closed |
| `expandable` | boolean |  |  | If alert can be expanded |
| `defaultExpanded` | boolean | true |  | Initial expanded / collapsed state. Default is `true`. Use in conjunction with `expandable` prop |
| `title` | string |  |  | Title of SectionMessage |
| `onClose` | (() => void) |  |  | Callback on close |
| `actions` | Partial<Record<"FIRST_ACTION" \| "SECOND_ACTION", ActionType>> |  |  | Actions set. Use the actions prop to let users act on the content in the section message |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-sectionmessage--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-sectionmessage--docs`
