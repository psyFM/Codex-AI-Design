# Modal

id: `hexa-ui-components-modal`
Импорт в React: `import { Modal } from '@kl/hexa-ui'`

Компонент Modal используется для отображения какой-либо информации или для подтверждения действия без перехода на другую страницу.

## Свойства

| Свойство | Значения | По умолчанию | Обяз. | Описание |
| --- | --- | --- | --- | --- |
| `header` | ReactNode |  |  | Header |
| `content` | ReactNode |  |  | Content |
| `actions` | Partial<Record<"FIRST_ACTION" \| "SECOND_ACTION" \| "THIRD_ACTION", ActionType>> |  |  | Actions set, use the actions prop to let users act on the content in the modal |
| `customButtons` | ActionType[] |  |  | More buttons for modal, need for backward compatibility with console Confirmation Popup |
| `footerExtra` | ReactNode |  |  | Extra footer content. For Onboarding component only |
| `mode` | default / error / success / warning / ai / onboarding |  |  | Color mode |
| `size` | small / large |  |  | Size |
| `theme` | light / dark |  |  | Custom theme |
| `dialog` | { position: ModalPosition; } |  |  | Enables dialog mode: no overlay, non-blocking, always small size, aligned to bottom with configurable horizontal position. |
| `testId` | string |  |  | Actual identifier for autotesting, will be passed to HTML attribute data-testid |
| `klId` | string |  |  | @deprecated Use 'testId' prop instead. Identifier for backward compatibility in autotesting, will be passed to HTML attribute kl-id |
| `componentType` | string |  |  |  |

## Примеры (stories)

- Playground: `?path=/story/hexa-ui-components-modal--playground`

Docs онлайн: `https://storybook.s1.ksc-web.avp.ru/hexa-ui/?path=/docs/hexa-ui-components-modal--docs`
